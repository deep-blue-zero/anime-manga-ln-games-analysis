---
title: ROAD TO THE TOP Character and Relationship State Ledger
artifact_id: UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER
artifact_type: character_relationship_state_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
version: "2.0"
status: canonical
scope: Evidence-bounded character states and directed interpersonal changes
source_boundary: "Blu-ray theatrical film UM-RTTT-2024-FILM-BD-W01 only ([0, 5948485) ms); 52 canonical character states and 53 directed relationship states accepted"
created: 2026-11-22
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: false
---

# Character and relationship state ledger

This ledger preserves what changes, for whom, under which conditions, and when that change becomes knowable. It implements the [analytical method](../00_Method/UM_RTTT_ANALYTICAL_METHOD.md) and routes interpretations through the [claim ledger](UM_RTTT_CLAIM_INTERPRETATION_LEDGER.md). **Accepted character states: 52 (`RTTT-BD-CS0001`–`CS0052`). Accepted directed relationship states: 53 (`RTTT-BD-RS0001`–`RS0053`, including `RS0051`–`RS0053` bounded directional backfills).** A name in the roster is an evidence-bounded identity binding; monograph qualification decisions live in [UM_RTTT_READINESS_AUDIT.md](../05_Run_State/UM_RTTT_READINESS_AUDIT.md).

## Film scope and independent-team record envelope

The sole intended primary narrative corpus is the supplied Blu-ray theatrical film, source unit `RTTT_FILM_BD`, witness `UM-RTTT-2024-FILM-BD-W01`. The complete film is one substantive unit. Sequence checkpoints preserve chronological knowledge and resumability; they do not create independently admitted episodes. The original episodic schemas are historical; no episodic witness is presumed available or admitted.

During the independent readings, this canonical ledger retains **zero accepted records**. Each team writes only its own counterpart under `07_Pre_Reconciliation/codex/03_Ledgers/` or `07_Pre_Reconciliation/gemini/03_Ledgers/`, relative to the installment root. The [independent-team contract](../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md) owns the common schema, namespace rules and later reconciliation mappings. Team-internal adoption is not canonical acceptance; no team observation or claim enters this accepted ledger before a separately authorized cross-model reconciliation and acceptance transaction.

Every film record carries this envelope in addition to the responsibility-specific schema below:

```yaml
source_unit: RTTT_FILM_BD
team_owner: TEMPLATE_CODEX_GEMINI_OR_LATER_CANONICAL_INTEGRATOR
team_namespace: TEMPLATE_CX_GM_OR_LATER_CANONICAL
analytical_basis_commit: TEMPLATE_VERIFIED_INTEGRATED_ARCHITECTURE_COMMIT
sequence_checkpoint_ids: []
contributor_and_contribution_ref: TEMPLATE
observation_freeze_ref: TEMPLATE
source_id: UM-RTTT-2024-FILM-BD-W01
source_sha256: TEMPLATE_VERIFIED_MANIFEST_HASH
selected_streams: {video: TEMPLATE_ABSOLUTE_INDEX, audio: TEMPLATE_ABSOLUTE_INDEX, subtitle: TEMPLATE_ABSOLUTE_INDEX}
japanese_language_witness_ref: TEMPLATE
source_interval_ms: {start: TEMPLATE_INTEGER, end: TEMPLATE_INTEGER}
cue_or_frame_ref: TEMPLATE_OR_NOT_APPLICABLE
source_clock: SOURCE_PRESENTATION_TIME_ZERO
neutral_source_anchor: TEMPLATE_HASH_STREAMS_HALF_OPEN_MS_AND_CUE_OR_FRAME
inspection_coverage_ref: TEMPLATE_ACTUAL_CHANNELS_AND_INTERVALS
epistemic_basis: TEMPLATE_OBSERVATION_EXPLICIT_STATEMENT_INFERRED_STATE_INTERPRETATION_HYPOTHESIS
team_review_state: TEMPLATE_PENDING_ADOPTED_QUALIFIED_REJECTED_OPEN
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
later_reconciliation_mapping_ref: UNASSIGNED
```

Use continuous `HH:MM:SS.mmm` source presentation time and half-open integer-millisecond intervals throughout; retain original PTS/time-base or sample positions for finer measurements. A neutral interval anchor identifies source material, not an agreed scene, observation or interpretation. Team IDs carry `RTTT-BD-CX-` or `RTTT-BD-GM-` before the object kind and monotonic counter. Never erase the team namespace or equate different observations merely because their intervals overlap. The common contract supplies stable later mappings without changing frozen IDs.

## Reserved and evidenced identities

| Local key | Canonical Latin-script name | Authoritative Japanese name | Verified Onscreen Cast Credit (`OBS0086`) | Narrative-state boundary (`RTTT_FILM_BD`) |
|---|---|---|---|---|
| `NTR` | Narita Top Road | ナリタトップロード | `中村カンナ` | Complete-film trajectory accepted (`SC002`–`037`) |
| `ADV` | Admire Vega | アドマイヤベガ | `咲々木 瞳` | Complete-film trajectory accepted (`SC002`–`037`) |
| `TMO` | T.M. Opera O | テイエムオペラオー | `徳井青空` | Complete-film trajectory accepted (`SC003`–`037`) |
| `OKT` | Okita Trainer | 沖田トレーナー | `土田 大` | Complete-film adult supporting trajectory accepted (16 canonical scenes; given name absent) |
| `CRN` | Curren Chan | カレンチャン | `篠原 侑` | Bounded roommate-witness trajectory accepted (`SC003`–`037`; <3 min screen time) |
| `DOT` | Meisho Doto | メイショウドトウ | `和多田美咲` | Bounded supporting states accepted (`SC003`–`037`) |
| `RIC` | Rice Shower | ライスシャワー | `石見舞菜香` | Bounded supporting states accepted (`SC005`–`037`) |
| `URA` | Haru Urara | ハルウララ | `首藤志奈` | Bounded supporting states accepted (`SC005`–`037`) |
| `OGU` | Oguri Cap | オグリキャップ | `高柳知葉` | Bounded senior/comedy states accepted (`SC009`–`037`) |
| `SIS_REP` | Admire Vega's Unborn Twin Sister | アドマイヤベガの妹 | **UNCREDITED** (no separate VA credit) | Bounded focalized dream/vision figure (`SC016`, `022`, `026`, `030`, `035`; ontology `OPEN`) |
| `NTR_FATHER` | Narita Top Road's Father | ナリタトップロードの父 | `赤城 進` | Single childhood flashback testimony (`SC006`; no given name) |
| `CAMEOS` | Special Week / King Halo / Seiun Sky | スペシャルウィーク / キングヘイロー / セイウンスカイ | `和氣あず未` / `佐伯伊織` / `鬼頭明里` | Brief hallway greetings only (`SC005`) |
| `RIVALS` | Rapid Builder / Nautical Tool / Avec Dream / Avec Blaze | ラピッドビルダー / ノーティカルツール / アベックドリーム / アベックブレイズ | Uncredited / race commentary | Bounded competitive roles only (`RACE01`, `09`, `11`) |
| `GROUPS` | Classmates (`CLASS`), Shopping-District Supporters (`SUPPORTERS`), Broadcast Announcer (`実況 本泉莉奈`) & Commentator (`解説 山本昌広`) | 同級生 / 商店街・ファン / 実況・解説 | Credited ensemble & `本泉莉奈` / `山本昌広` | Aggregate social & broadcast witnesses (`SC002`–`037`) |

Add other characters only after identity and source appearance are established; retain the authoritative Japanese spelling and record aliases without conflating historical horse and fictional character. Trainer, teammate, supporter and rival are roles to investigate, not preloaded states. Do not infer anyone's behavior from a franchise profile or real horse biography.

## Character-state schema

Allocate `RTTT-BD-CX-CS0001` or `RTTT-BD-GM-CS0001` only after observing a film source interval. The following is an **unallocated template**.

```yaml
character_state_id: TEMPLATE_UNALLOCATED
character_key: TEMPLATE
source_unit: RTTT_FILM_BD
sequence_checkpoint_ids: []
source_id: TEMPLATE_MANIFEST_ID
source_interval: {start: TEMPLATE, end: TEMPLATE}
scene_id: TEMPLATE
observation_ids: []
entering_state_ref: TEMPLATE_OR_FIRST_OBSERVED
dramatic_time: TEMPLATE
disclosure_time: TEMPLATE
knowledge_boundary: TEMPLATE_FILM_CHECKPOINT_AND_INTERVAL
explicit_self_report: TEMPLATE_OR_NOT_EXPRESSED
other_character_attribution: TEMPLATE_OR_NONE
observed_actions_and_decisions: TEMPLATE
observed_expression_gesture_and_delivery: TEMPLATE_WITH_CHANNEL_LIMITS
stated_goal_or_obligation: TEMPLATE_OR_UNAVAILABLE
interpreted_emotional_psychological_motivational_state: TEMPLATE_OR_OPEN
public_presentation_vs_private_witness: TEMPLATE_OR_UNTESTED
trigger_and_response: TEMPLATE
consequence_and_exit_state: TEMPLATE_OR_UNRESOLVED
constraints_or_counterexamples: []
state_change_or_later_disclosure: TEMPLATE_CHANGE_DISCLOSURE_UNCERTAIN
claim_ids: []
alternative_explanations: []
evidentiary_strength: TEMPLATE_HIGH_MODERATE_LOW_UNASSESSABLE
critical_review_and_reconciliation_ref: TEMPLATE
record_state: DRAFT
```

Keep observation and interpretation visibly separate. A character saying she is confident supports a self-report; it does not by itself establish confidence. Distinguish outward performance, observed choices, interior speech and another character's attribution. Psychological descriptions remain evidence-bounded interpretations, never clinical diagnoses. A goal, fear or obligation not expressed or tested remains unknown.

## Directed relationship schema

Allocate `RTTT-BD-CX-RS0001` or `RTTT-BD-GM-RS0001`. A relationship state is directional: A's conduct toward B does not establish B's reciprocal feeling. Link two records when mutuality is actually supported. Use named participants rather than pronouns whose referent is unclear.

```yaml
relationship_state_id: TEMPLATE_UNALLOCATED
source_unit: RTTT_FILM_BD
sequence_checkpoint_ids: []
source_id: TEMPLATE_MANIFEST_ID
source_interval: {start: TEMPLATE, end: TEMPLATE}
from_character: TEMPLATE
to_character_or_group: TEMPLATE
scene_id: TEMPLATE
observation_ids: []
entering_relationship_ref: TEMPLATE_OR_FIRST_OBSERVED
interaction_and_context: TEMPLATE
verbal_address_and_register: TEMPLATE_OR_UNAVAILABLE
gesture_proximity_shared_activity: TEMPLATE_OR_NOT_OBSERVED
support_competition_disclosure_or_boundary: TEMPLATE
response_and_reciprocity: TEMPLATE_OR_UNKNOWN
interpreted_relationship_change: TEMPLATE_OR_OPEN
alternative_readings: []
counterevidence_and_asymmetry: []
knowledge_boundary: TEMPLATE
related_character_state_ids: []
claim_ids: []
evidentiary_strength: TEMPLATE
critical_review_and_reconciliation_ref: TEMPLATE
record_state: DRAFT
```

Consider friendship, admiration, rivalry, recognition, intimacy and romantic subtext as potentially different readings. Preserve alternatives when the source does not decide between them. Emotional intensity, physical closeness or a supportive gesture alone does not establish romantic intent. Negative evidence requires a real opportunity in the inspected source; a relationship dimension not tested is `UNTESTED`, not absent.

## Prospective and longitudinal discipline

At each sequence checkpoint's entering boundary, reference only earlier inspected film states in that team's own ledger. Record local events before adding a film-end retrospective interpretation. Preserve a pre-disclosure reading even if later film evidence changes it. Historical knowledge, original episodic material, games and other anime are excluded from the character's knowledge state unless this film itself establishes the information.

Track situational variation: conduct under pressure versus ordinary interaction, speech versus action, effort versus self-presentation, response to another's success versus one's own result, and what remains unknown. These are questions, not required traits for the three leads. A single action cannot establish a durable behavioral rule without a bounded rationale and a counterexample search.

## Qualification and portrait responsibility

This ledger supplies evidence for later character and relationship synthesis; it is not a substitute for a self-contained portrait. At specialist-synthesis readiness, assess every character for whom admitted evidence supports differentiation, including supporting characters. Record the decision in the project's readiness audit home with identity, boundary, evidence-based rationale, largest gaps, next trigger and a real monograph path once one exists. Outcomes follow the initiation policy: `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE`, `REASSESS_AFTER_REVISION`. No outcomes are assigned at bootstrap, and no placeholder monographs are created.

## Append and revision rules

New observations create new state records; they do not silently replace an earlier state. Keep each record's film checkpoint, source interval and knowledge boundary immutable. An interpretation correction adds a dated entry referencing prior/new claim states and affected records. Use `DRAFT`, `ACCEPTED`, `DISPUTED`, `CORRECTED` or `WITHDRAWN`; retain withdrawn IDs. Preserve independent specialist contributions and the integrator's critical-review dispositions through the film transaction record. A claim revision may change the current interpretation of a state without rewriting the historical observation.

## Accepted states

**Common Envelope:** Witness `UM-RTTT-2024-FILM-BD-W01` (`sha256: 6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f`, streams `v0/a1/s2`, continuous MKV clock `[0, 5948485)` ms), `canonical_acceptance: ACCEPTED_CANONICAL_RECONCILED`, `reconciliation_ref: ../05_Run_State/UM_RTTT_CROSS_MODEL_RECONCILIATION_RECORD.md`.

### 1. Accepted Canonical Character States (`RTTT-BD-CS0001`–`CS0052`)

*(Reconciles all `47` Codex `CX-CS*` and `32` Gemini `GM-CS*` records without dropping ordinary-life variation, counterexamples, or explicit self-report vs. conduct distinctions.)*

| CS ID | Key | Scene / Interval | Entering -> Observed Conduct, Speech & Delivery | Interpreted State, Counterexamples & Limits | Originating IDs (`CX` / `GM`) | OBS / CLM |
|---|---|---|---|---|---|---|
| `CS0001` | `NTR` | `SC002` `[65607, 143000)` | Wins `弥生賞`, laughs breathlessly (`ふふっ`), waves warmly to cheering stands | Public warmth & reciprocal joy (`応えたい`); early baseline prior to GI setback | `CX-CS0001-L` / `GM-CS0001` | `OBS0003–04` / `CLM0001` |
| `CS0002` | `ADV` | `SC002` `[105480, 148000)` | Vows mid-race `負けられない あの子のためにも！`; runs 2nd as `1番人気`, isolated via rack-focus panting in rain (3 vapor breaths), zero celebration | Private strain/dissatisfaction & expressed obligation to unnamed beneficiary; exact identity still withheld | `CX-CS0002-L` / `GM-CS0009` | `OBS0004–05` / `CLM0008` |
| `CS0003` | `NTR` | `SC004`–`005` `[243000, 491000)` | Dawn cone stumble (upright) scraping left anterior thigh; greets classmates warmly (`委員長`), lets `ADV` bandage thigh at washbasin; calls `ADV` her ideal (`理想の姿そのもの`, `弥生賞は 目いっぱい走れました`) & enthusiastically wraps `ADV`'s recoiling handshake | Earnest practical diligence & unguarded collegiality; revises Codex knee->left thigh & restores `NTR` as speaker of `走れました` | `CX-CS0003-L`, `CX-CS0004-L` / `GM-CS0001`, `GM-CS0002` | `OBS0009, 012, 014–15` / `CLM0002` |
| `CS0004` | `ADV` | `SC005` `[386000, 516500)` | Notices `NTR`'s left-thigh scrape in class, kneels at washbasin applying tan dressing (`放っておくと よくないから`); states plainly she cannot keep losing (`特に 弥生賞で先着されたあなたには`); curls right hand back before yielding to `NTR`'s clasp, then inspects palm, clutches white ribbon & vows to absent `お姉ちゃん` | Guarded emotional armor paired with quiet practical decency; addressee still undisclosed | `CX-CS0005-L` / `GM-CS0009` | `OBS0012–16` / `CLM0008` |
| `CS0005` | `OKT` | `SC004`, `006` `[275000, 709000)` | Gruff cone critique, shields eye beneath cap brim (`320 s`), kneels for anxious child `NTR`, studies laptop replays, calls `ADV` `やっこさん`, affirms `NTR` (`逃げねえ`) | Analytical yet protective veteran coach; dry restraint masks quiet emotional investment | `CX-CS0006-L` / `GM-CS0022` | `OBS0011, 017–19` / `CLM0005` |
| `CS0006` | `NTR_FATHER` | `SC006` `[532115, 568985)` | Tells `OKT` young `NTR` is clumsy like himself (`不器用なんだよなあ`) yet opposite in personality & earnest | Attributed family witness grounding `NTR`'s clumsy-earnest baseline; single scene only | `CX-CS0047-L` / `GM-OBS0013` | `OBS0017` / `CLM0002` |
| `CS0007` | `NTR` | `SC006` `[572906, 621333)` | Child `NTR` anxious before youth dirt race, then beams waving right arm overhead after winning `ちびっこクラブ ★★★ 交流大会` | Longitudinal continuity of joyful sincerity from childhood to present | `CX-CS0007-L` / `GM-OBS0014` (`GM-CS0001` flashback) | `OBS0018` / `CLM0002` |
| `CS0008` | `TMO` | `SC007` `[709542, 750000)` | Celebrated on `週刊トゥインクル` (`毎日杯`) & street screen (`3連勝で 重賞初制覇`), theatrical poise | Public Overlord confidence; immediately tested by next private scene | `CX-OBS0021`/`CX-SC033` / `GM-CS0017` | `OBS0020` / `CLM0012` |
| `CS0009` | `TMO` | `SC008` `[753000, 769500)` | Dark bedroom ~2:10 AM: sweaty eye snaps open, bolts upright panting before steadying gaze on red-circled 4-date calendar (**no dream imagery shown**) | Acute private schedule pressure/distress without asserting an unshown dream cause (`CX R-06` reconciled with `GM OBS0017`) | `CX-CS0008-L` / `GM-CS0017` | `OBS0022` / `CLM0012` |
| `CS0010` | `TMO` | `SC008` `[770500, 893000)` | `2ヶ月前`: unwraps left-ankle bandage, laughs generously through `DOT`'s `LAP-000` error, wins dirt maiden & `#13` `HANSHIN` turf, faces empty stands claiming main-role future | Theatricality deployed as generous encouragement & self-propelling ambition amid post-injury urgency | `CX-CS0009-L` / `GM-CS0017` | `OBS0023–26` / `CLM0011–12` |
| `CS0011` | `DOT` | `SC008` `[778000, 836000)` | Anxious stammering (`おケガが治ったばかりなのに`), hits wrong stopwatch button, urges rest (`もう頑張りすぎですよ`), cheers dirt win | Devoted yet health-protective helper, not mere comic foil | `CX-CS0010-L` / `GM-CS0027` | `OBS0023–24` / `CLM0012` |
| `CS0012` | `TMO` | `SC009` `[893000, 985000)` | Drops grandiosity to candid admission (`疲労でボロボロさ`) while 3 white thigh `湿布` show under table; shifts from confidence to conviction (`自信が確信に`) after `OGU`'s word | Demonstrates openness to senior counsel & physical honesty beneath bravado | `CX-CS0011-L` / `GM-CS0017` | `OBS0027–28` / `CLM0012` |
| `CS0013` | `OGU` | `SC009` `[911000, 980000)` | Speaks cheek-stuffed then clean calm alto naming `毎日杯` & endorsing Satsuki entry (`ああ 君は出るべきだ`) | Understated senior authority paired with deadpan appetite comedy | `CX-CS0044-L` / `GM-CS0030` | `OBS0027` / `CLM0012` |
| `CS0014` | `CRN` | `SC010` `[995000, 1020000)` | Bubbly `ウマスタ` invite -> instant sober drop of smile the second `ADV` leaves dorm | Quiet observant vigilance contradicting flat influencer stereotype | `CX-RS0011-L` (no `CX-CS`) / `GM-CS0025` | `OBS0029` / `CLM0016` |
| `CS0015` | `ADV` | `SC010` `[995000, 1054000)` | Neat dorm side (weights, whey protein, star chart), refuses dinner politely, trains alone at night (`償えないから`) | Disciplined solitary preparation; isolates without overt hostility yet | `CX-CS0012-L` / `GM-CS0010` | `OBS0029` / `CLM0008` |
| `CS0016` | `NTR` | `SC010`–`011` `[1054000, 1233000)` | Imagines black-void phantom `ADV` (`1056.5 s`); visibly tense entering rainy Satsuki Gate `#7` as `2番人気` | Anticipatory competitive pressure before first Classic GI | `CX-CS0013-L` (pt) / `GM-CS0003` (pt) | `OBS0030–32` |
| `CS0017` | `NTR` | `SC012`–`014` `[1274000, 1653277)` | Boxed inside rail + hesitates to burn legs -> finishes 3rd; unguarded plain outburst (`取りたかったな 私が`) -> double cheek slap (`1445.1 s`) & smile; reviews replay with `OKT`, accepts orthodox refinement & vows `ダービートレーナー` | Genuine grief/frustration beneath politeness; disciplined active reset and accountable forward focus | `CX-CS0013-L` (pt), `CX-CS0015-L` / `GM-CS0003` | `OBS0034–39` / `CLM0003` |
| `CS0018` | `ADV` | `SC011`–`013` `[1190000, 1523022)` | Analyst reads calm exterior (`落ち着いていますね`), yet abruptly stalls entering rainy homestretch; collapses self-blaming pre-race illness (`レース直前に体調崩して…`), tapes bare ankle at midnight rail renewing vow to `お姉ちゃん` | Disjunction between composed public surface and unexplained competitive faltering; frames physical setback as moral failure | `CX-CS0014-L` / `GM-CS0010` | `OBS0031, 034, 038` / `CLM0019` |
| `CS0019` | `TMO` | `SC012`–`013` `[1365000, 1449000)` | Surges outside to win Satsuki Sho, letting out rare breathless tear-bright laugh post-wire | Authentic emotional exhilaration breaking through performative mask | `CX-OBS0035` (no `CX-CS`) / `GM-CS0018` | `OBS0035–36, 038` / `CLM0012` |
| `CS0020` | `OKT` | `SC014` `[1560000, 1662000)` | Calm replay diagnosis (Nakayama turns + rain vs. stride; polish orthodox style); deflects classmates (`プレッシャーかけてくれんなよ`) | Technical clarity paired with protective management of social expectation | `CX-CS0015-L` (context) / `GM-CS0022` | `OBS0039` / `CLM0005` |
| `CS0021` | `TMO` | `SC015` `[1696000, 1764000)` | Shifts cleanly from buoyant press showmanship to warm low-centered sincerity reassuring `DOT` (`君もいずれ…`) | Deliberate empathetic generosity toward anxious peer | `CX-CS0016-L` / `GM-CS0019` | `OBS0040` / `CLM0011` |
| `CS0022` | `DOT` | `SC015` `[1731000, 1764000)` | Shifts from camera-shy stammering to hushed, stammer-free personal vow (`私も… いつかは…`) | Independent seed of personal ambition beyond supporting `TMO` | `CX-CS0043-L` / `GM-CS0027` | `OBS0040` / `CLM0011` |
| `CS0023` | `ADV` | `SC016` `[1810000, 2066000)` | Recalls weeping after childhood `ポニーカップ` win; discloses unborn twin sister & `償い` penance; brews 2 star mugs (setting one aside); wakes sobbing from choir dream | Core disclosure: racing framed as existential debt rather than personal joy; Eyecatch #2 untied laces | `CX-CS0017-L`, `CX-CS0018-L` / `GM-CS0011` | `OBS0041–44` / `CLM0007–08` |
| `CS0024` | `SIS_REP` | `SC016` `[1996000, 2042000)` | Bright joyful sunlit runner calling `お姉ちゃん！` in hall-reverbed soprano over ethereal choir | Stage 1 representation: joyful luminous memory/vision (ontology `OPEN`) | `CX-CS0018-L` (context) / `GM-CS0031` | `OBS0043` / `CLM0009` |
| `CS0025` | `NTR` | `SC017` `[2066000, 2145000)` | Encounters town Derby posters; eats almost whole cafeteria plate (leaving 1 carrot + 1 pea), smiles deflecting concern | Quiet accumulation of external expectation without clinical appetite collapse (`OBS0012-R`) | `CX-CS0019-L` / `GM-CS0004` | `OBS0045` / `CLM0003` |
| `CS0026` | `RIC` | `SC017` `[2107000, 2131000)` | Softly checks health & names exact source (`プレッシャー… だよね / どこに行っても ダービーのことばかりだし`) | Acute understated emotional perceptiveness despite shy manner | `CX-CS0045-L` / `GM-CS0028` | `OBS0045` / `CLM0003` |
| `CS0027` | `URA` | `SC017` `[2103000, 2137000)` | Notices leftover carrot, cheers earnestly (`すっごい頑張り屋さんだから きっと大丈夫だよ`) | Warm literal sincerity inadvertently amplifying performance expectations | `CX-OBS0052` (no `CX-CS`) / `GM-CS0029` | `OBS0045` / `CLM0003` |
| `CS0028` | `ADV` | `SC018` `[2332833, 2385000)` | Blushes pink at paired extended palms, crinkles PET bottle (no visible crease), rejects (`私には関係ない`), yet holds same half-full bottle at night murmuring `私は独りでいい` | Active internal conflict: genuine emotional pull toward rivals suppressed by chosen solitude | `CX-CS0020-L` / `GM-CS0011` | `OBS0046–47` / `CLM0008` |
| `CS0029` | `ADV` | `SC020`–`021` `[2680000, 2810000)` | Shifts mid-Derby from `勝たなきゃ` to `勝ちたい！この2人に` (`私だって！`); wins by `クビ`, inspects asymmetric gloved/bare palms, smiles unguardedly | **Key counterexample:** Experiences authentic competitive joy *before* Derby win, refuting flat joyless-penitent caricature | `CX-CS0021-L` / `GM-CS0012` | `OBS0049–51` / `CLM0007` |
| `CS0030` | `TMO` | `SC021` `[2810500, 2819500)` | Finishes 3rd; bows head (ambiguous static jaw moisture beneath bangs), exhales `ふぅ…`, lifts dry noble smile & applauds `ADV` | Magnanimous sportsmanship under disappointment; tear vs. sweat kept `SOURCE_AMBIGUOUS` | `CX-OBS0066` (no `CX-CS`) / `GM-CS0019` | `OBS0051` / `CLM0012` |
| `CS0031` | `NTR` | `SC021` `[2830000, 2889000)` | Executes ideal race (`完璧にできた`) yet loses by `クビ`; breaks down alone on turf in choked skyward wail | Rupture of effort=victory equation; catalyst for summer worthiness crisis | `CX-CS0022-L` / `GM-CS0005` | `OBS0052` / `CLM0003–04` |
| `CS0032` | `OKT` | `SC021` `[2865500, 2885000)` | Warm poignant smile -> closes eyes -> **pulls cap deeply over eyes with BOTH hands**, whispering `力は出し切った… よくやったぞ` | Concealed paternal grief & deep pride in `NTR`'s complete effort | `CX-CS0022-L` (context) / `GM-CS0023` | `OBS0052` / `CLM0005` |
| `CS0033` | `ADV` | `SC022` `[2890726, 2948500)` | Post-Derby nightmare (tendrils, `3.00 s` iris reflection); wakes crying, presses hand flat then crumples pajama shirt over heart (`あなたのための心臓なのに… 忘れた`) | Victory joy reinterpreted as betrayal of twin sister; triggers punishing ascetic relapse | `CX-CS0023-L` / `GM-CS0012` | `OBS0053` / `CLM0008` |
| `CS0034` | `SIS_REP` | `SC022` `[2901000, 2913250)` | Shadow-eyed figure in empty stadium delivering slow, hollow, accusatory `私を忘れるくらい` (fresh recording, heavy cavern echo) | Stage 2 representation: punitive guilt interrogator (`OPEN` ontology) | `CX-RS0041-L` (no `CX-CS`) / `GM-CS0031` | `OBS0053` / `CLM0009` |
| `CS0035` | `NTR` | `SC023`, `025` `[2954000, 3315000)` | Stiff camp drills (`力んでる`), defies rest hauling tractor tires; remade banner triggers sudden left-hand clench (`3176.17 s`, static hold) & forced cheer collapsing to dread; stiffly refuses festival sparklers | Escalating overcompensation and performative bright-masking under perceived debt | `CX-CS0024-L` / `GM-CS0005` | `OBS0054, 057–58` / `CLM0003` |
| `CS0036` | `ADV` | `SC024` `[3066000, 3091125)` | Halts/winces (`3080.1 s`, no leg grab), shouts `来ないで！` (zero contact -> startled phone drop), visibly remorseful (`あっ`), **speaks `撮らないから` onscreen in lip-sync** (`3089.9–3090.8 s`) before leaving | Active self-isolation laced with instant guilt; overturns `GM CR OBJ002` & `CX P-OBS0071` | `CX-RS0022-L` / `GM-CS0013` / `BF2-B10` | `OBS0055–56` / `CLM0016` |
| `CS0037` | `CRN` | `SC024`, `026` `[3053000, 3335000)` | Startled into dropping phone (`3085 s`), stands silently watching `ADV` leave; midnight futon vigil whispers `アヤベさん 壊れちゃう…` | Sustained quiet protective watch without knowing `ADV`'s twin secret or intruding | `CX-CS0025-L` / `GM-CS0025` | `OBS0055, 059` / `CLM0016` |
| `CS0038` | `URA` & `RIC` | `SC025` `[3285000, 3319000)` | `URA` earnest malapropism `うえっ！？ ふがいあったよ！`; `RIC` catches `NTR`'s strained smile & shoves chocolate-carrot skewer into `URA`'s mouth (`3296 s`) to redirect | Contrasting peer support styles: oblivious literal cheer vs. quick tactile tact | `CX-CS0046-L` (`URA`) / `GM-CS0028`, `GM-CS0029` | `OBS0058` / `CLM0003` |
| `CS0039` | `ADV` & `SIS_REP` | `SC026` `[3349000, 3383000)` | `SIS_REP` warm affectionate praise (`よかったね… だから 私ね…`) **physically overlapped mid-phrase** (`3364.42 s`) by `ADV`'s sobbing `ごめんね` | **Key counterexample:** Sister-labelled voice affirms rivalry joy *before* Kikuka; `ADV`'s own guilt silences approval (`CX-R0018-R` + `BF2-B11`) | `CX-RS0042-L` / `GM-CS0013`, `GM-CS0031` | `OBS0059` / `CLM0009` |
| `CS0040` | `OKT` | `SC023`, `026`, `028` `[2990000, 3816000)` | Halts stiff drills, drops to **singular bare `お前`** (`PGS 918`), pivots to kids' clinic (`6(金)`), listens at rose shore pinching cap brim (`3741.5 s`), reframes persistence (`戦い続けるから`), holds shoulders, wipes tear with left thumb, rests hand on bowed head | Adaptive veteran mentor bridging technical load management and fatherly psychological care without romantic subtext (`CX R-04`) | `CX-RS0024-L` (no `CX-CS`) / `GM-CS0023` | `OBS0054, 059, 061` / `CLM0005` |
| `CS0041` | `TMO` | `SC027` `[3428000, 3501000)` | Absorbs `ラムネ王` spray with comic flourish (`サイダーも滴るいい僕！`), then drops to grave low mezzo (`彼女はあまりにも危うい`) spotting `ADV` | Perceptive rival diagnostic clarity coexisting with self-mocking comedy | `CX-CS0026-L` / `GM-CS0020` | `OBS0060` / `CLM0011–12` |
| `CS0042` | `NTR` | `SC028`–`029` `[3610000, 3970000)` | Cracks forced cheer on seeing tidal reflection, confesses fear (`資格、ありません！`), weeps openly in `OKT`'s care; bites grilled carrot joyfully & escalates `頑張ります` x3 | Emotional recovery via receiving care rather than forcing perfection | `CX-CS0027-L`, `CX-CS0028-L`, `CX-CS0029-L` / `GM-CS0006` | `OBS0061–62` / `CLM0004` |
| `CS0043` | `ADV` | `SC027`, `030` `[3490000, 4048000)` | Touches outer left calf above left-ankle bandage (`3491 s`); foggy bare-legs dream (`お姉ちゃんの脚は 菊花賞までで…`); wakes with **exclusively left leg bandaged**, laughs hollowly (`ちゃんと罰があったのね / いいよ 壊して`) | Peak self-destructive fatalism: bodily limit welcomed as deserved penance (`病院…異常はなかった`) | `CX-CS0030-L` / `GM-CS0013`, `GM-CS0014` | `OBS0060, 063` / `CLM0008` |
| `CS0044` | `NTR` | `SC031`–`032` `[4082000, 4498000)` | Loses Kyoto `11R` GII by `クビ` -> double cheek slap (`4113 s`), pursues `ADV` switching to `あなた` + plain `勝負がしたい`; doubts `OKT`'s `最善` tactic at vending machine -> bursts into office with withheld request | Recovery holds under repeat defeat; transitions from deferential compliance to self-authored resolve | `CX-CS0031-L`, `CX-CS0033-L` / `GM-CS0007` | `OBS0064–66` / `CLM0004` |
| `CS0045` | `ADV` | `SC031`–`032` `[4153000, 4240000)` | Electric cyan-blue eye flame (`4157.5 s`, music hard-cuts), rejects `NTR` (`あなたの走りなんて どうでもいい / 私は ただ勝つだけ`); icy formal TV interview armor (`関係ありません`) | Peak defensive withdrawal erecting deliberate hostility to sever attachment | `CX-CS0032-L` / `GM-CS0014` | `OBS0065–66` / `CLM0008` |
| `CS0046` | `TMO` | `SC032`, `034` `[4350000, 4870000)` | Vending machine bold `あるはずがないだろう` softens to earnest personal question (`君には行くべき道が…`); tunnel back-slap breaks tension before warm earnest alto & commanding challenge | Catalyzes `NTR`'s self-authorship without lecturing; calibrates register to peer needs | `CX-CS0034-L` / `GM-CS0020`, `GM-CS0021` | `OBS0066, 072` / `CLM0011` |
| `CS0047` | `NTR` | `SC033`–`034` `[4542000, 4828300)` | Courtyard confrontation (`あなた` x2, `アヤベさん` x11, plain `〜たい` x2): re-grasps `ADV`'s left hand after violent slap, encloses gently (`72.4 s`), initiates release & bows politely; office flashback declares `私らしい走り` | Fierce unshakeable conviction & care paired with unresolved persistence-after-refusal boundary tension | `CX-CS0035-L`, `CX-CS0037-L` (`L-REC09`) / `GM-CS0007`, `GM-CS0008` | `OBS0067–68, 071` / `CLM0014` |
| `CS0048` | `ADV` | `SC033` `[4516000, 4733833)` | Violently slaps Contact #1 (`やめてっ！！`, voice crack: `あなたは まぶしすぎるの / 星が見えなくなってしまう`), yet stays completely passive/still during Contact #2 (`私には必要ない そんなもの`); twin V-shadows -> Eyecatch #4 fastened boots | Protective armor visibly fractured; unspoken emotional pivot foreshadowed by tied white laces & buckled straps | `CX-CS0036-L` / `GM-CS0015` | `OBS0067–69` / `CLM0008` |
| `CS0049` | `NTR` | `SC035`–`037` `[4938350, 5688000)` | Patient rail strategy -> Corner-4 surge (`これが私…`) -> wins Kikuka Sho over `TMO`; tearful joy, beams arm-raised in triad photo, joins fist-bump, anchors center of Winning Live | Integrates composure, straightforward personal style, and shared triad joy | `CX-CS0038-L`, `CX-CS0040-L` / `GM-CS0008` | `OBS0073, 076–82` / `CLM0004` |
| `CS0050` | `ADV` & `SIS_REP` | `SC035`–`037` `[5168000, 5688000)` | Crimson panic -> `まだ…走り…たい` blackout -> `15.5 s` fingertip tent with warm absolving sister (`運命は私が持っていくから`) -> reused courtyard stems -> unbroken 6th-place stride -> `5.0 s` turf grounding & ear-perk (`ありがとう / これから もっと頑張るから / 見ていてね`) -> **folded-arm small blushing smile in photo** -> understated `私だって` fist-bump | Unsentimental release from guilt penance; realistic bounded recovery preserving introverted poise & physical limits (`CLM0010`) | `CX-CS0039-L`, `CX-CS0041-L` (`R-05b`) / `GM-CS0016`, `GM-CS0032` | `OBS0074–78, 080–82` / `CLM0009–10` |
| `CS0051` | `TMO` | `SC035`–`037` `[5091800, 5688000)` | Boxed in at Corner 4 -> fierce roaring surge (`5299.6 s`, crimson eyes `5345 s`) -> finishes 2nd; concedes gracefully onscreen (`今回は完敗だ`); initiates backstage fist-bump | Completes triad rivalry in gracious defeat without collapsing confidence or dignity | `CX-CS0042-L` / `GM-CS0021` | `OBS0073, 076–77, 079–82` / `CLM0012` |
| `CS0052` | `OKT`, `CRN`, `OGU`, `DOT` | `SC035`–`037` `[5325000, 5688000)` | `OKT` wet-eyed cap-on roar (`頂点への道を！`), fist before mouth post-win, pink lightstick smile (`SC037`); `OGU` deadpans over 5 skewers (`まだこんなにある`), `DOT` `いつか私も`; `CRN` sheds unwiped tears capturing triad photo | Grounded relational witnesses completing their bounded roles without exceeding film evidence | `CX-OBS0107`/`CX-RS0040-L` / `GM-CS0024`, `GM-CS0026`, `GM-CS0027`, `GM-CS0030` | `OBS0076–77, 080, 082` / `CLM0005, 016` |

### 2. Accepted Canonical Directed Relationship States (`RTTT-BD-RS0001`–`RS0053`)

*(Preserves strict directionality `From -> To`, recovering ALL `48/48` Codex `CX-RS*-L` and `23/23` Gemini `GM-RS*` directed vectors; `RS0051`–`RS0053` are bounded directional backfills appended per Section 1 append rules without modifying `RS0001`–`RS0050`.)*

| RS ID | Direction (`From -> To`) | Scene / Interval | Observed Interaction, Address & Reciprocity | Interpreted Relationship State & Counterevidence | Originating IDs (`CX` / `GM`) | OBS / CLM |
|---|---|---|---|---|---|---|
| `RS0001` | `NTR -> ADV` | `SC005` `[435000, 491000)` | Polite `アヤベさん`, praises `初重賞`, calls `ADV` her ideal (`理想の姿そのもの`, `弥生賞は 目いっぱい走れました`), extends hand & closes distance to wrap `ADV`'s recoiling fist | Admiring collegial warmth crossing polite distance with earnest persistence | `CX-RS0005-L` / `GM-RS0001` | `OBS0013–15` / `CLM0013` |
| `RS0002` | `ADV -> NTR` | `SC005` `[386000, 516500)` | Notices `NTR`'s left-thigh scrape & kneels at washbasin applying dressing (`放っておくと よくないから`); states plainly she cannot keep losing (`特に 弥生賞で先着されたあなたには`); curls right hand back before yielding passively to clasp; privately vows `あの子にも、誰にも` | Practical everyday decency paired with guarded boundary maintenance and immediate competitive recognition | `CX-RS0004-L`, `CX-RS0006-L` / `GM-RS0004` | `OBS0012, 014–16` / `CLM0013` |
| `RS0003` | `OKT -> NTR` | `SC004`, `006` `[275000, 709000)` | `お前さん`; gruff cone critique, kneels gently for anxious child, affirms `逃げねえ` | Protective veteran mentorship balancing realism and deep trust | `CX-RS0002-L` / `GM-RS0014` | `OBS0011, 017–19` / `CLM0005` |
| `RS0004` | `NTR -> OKT` | `SC004`, `006` `[243000, 621333)` | Polite `トレーナーさん`; earnest compliance, childhood bond, `恩返し` vow | Trusting pupil devotion | `CX-RS0001-L` / `GM-RS0012` | `OBS0009, 018` / `CLM0005` |
| `RS0005` | `NTR_FATHER -> NTR` | `SC006` `[532115, 568985)` | Affectionate pride in clumsy-earnest daughter (`不器用なんだよなあ`) | Grounding familial perspective without pressure | `CX-CS0047-L` (no `CX-RS`) / `GM-OBS0013` | `OBS0017` |
| `RS0006` | `NTR -> CLASS/SUPPORTERS` | `SC002`, `005` `[94000, 491000)` | Voluntary wish (`応えたい`), warm smiling waves, cheerful `委員長` notebook & study help | Reciprocal public gratitude (`応えたい`); not yet strained | `CX-RS0044-L`, `CX-RS0003-L` / `GM-RS0023` | `OBS0003, 012` / `CLM0003` |
| `RS0007` | `DOT -> TMO` | `SC008` `[778000, 885000)` | Stammering admiration (`すごいです〜`) paired with anxious health concern (`おケガが治ったばかりなのに / もう頑張りすぎですよ`) | Devoted assistant who actively monitors `TMO`'s physical toll | `CX-RS0008-L` / `GM-RS0018` | `OBS0023–24` / `CLM0012` |
| `RS0008` | `TMO -> DOT` | `SC008` `[795000, 813000)` | Turns `LAP-000` blunder into playful praise (`光の速さ / 君のおかげで`) | Generous theatrical reframing shielding `DOT` from embarrassment | `CX-RS0007-L` / `GM-RS0019` | `OBS0023` / `CLM0011` |
| `RS0009` | `OGU -> TMO` | `SC009` `[921000, 980000)` | Calm plain `君`; names `毎日杯`, endorses Satsuki Sho (`ああ 君は出るべきだ / きっといい勝負になる`) | Senior peer recognition catalyzing `TMO`'s resolve | `CX-RS0010-L` / `GM-CS0030` | `OBS0027` / `CLM0012` |
| `RS0010` | `TMO -> OGU` | `SC009` `[911000, 985000)` | Seeks `OGU`'s table, candidly admits `疲労でボロボロさ`, absorbs counsel (`自信が確信に`) | Rare unguarded receptivity to an elder peer | `CX-RS0009-L` / `GM-CS0017` | `OBS0027–28` / `CLM0012` |
| `RS0011` | `CRN -> ADV` | `SC010` `[990000, 1020000)` | Bubbly dinner invite -> silent worried expression once `ADV` leaves | Unspoken roommate vigilance without intrusive questioning | `CX-RS0011-L` / `GM-RS0016` | `OBS0029` / `CLM0016` |
| `RS0012` | `ADV -> CRN` | `SC010` `[993000, 1008000)` | Terse polite decline (`先に寝てて`), exits to train alone | Distant courtesy maintaining protective privacy | `CX-CS0012-L` (no `CX-RS`) / `GM-RS0017` | `OBS0029` / `CLM0016` |
| `RS0013` | `NTR -> ADV` | `SC010`, `012` `[1054000, 1335000)` | Dreams phantom `ADV` overtaking; glances back alarmed (`アヤベさん！？`) passing stalled `ADV` in Satsuki | Intimidated admiration mixed with immediate sympathetic concern mid-race | `CX-CS0013-L`, `CX-OBS0008-L` / `GM-OBS0023`, `GM-OBS0027` | `OBS0030, 034` / `CLM0013` |
| `RS0014` | `OKT -> NTR` | `SC014` `[1560000, 1662000)` | Calm post-Satsuki technical reassurance; shields `NTR` from classmates (`プレッシャーかけてくれんなよ`) | Active buffer between public expectation and athlete confidence | `CX-CS0015-L` (context) / `GM-RS0014` | `OBS0039` / `CLM0005` |
| `RS0015` | `TMO -> DOT` | `SC015` `[1738000, 1755000)` | Drops bravado into warm sincere prediction (`君もいずれ…`) | Genuine mentorship elevating a shy peer's self-belief | `CX-RS0038-L` / `GM-RS0019` | `OBS0040` / `CLM0011` |
| `RS0016` | `DOT -> TMO` | `SC015` `[1731000, 1764000)` | Breathless awe -> quiet personal vow (`私も… いつかは…`) | Converts devotion into nascent independent ambition | `CX-RS0039-L` / `GM-RS0018` | `OBS0040` / `CLM0011` |
| `RS0017` | `ADV -> SIS_REP` | `SC016` `[1810000, 2063144)` | Brews 2nd star mug for absent sister, frames racing as `償い`, weeps waking from camp dream | Survivor-guilt devotion binding existence to unpaid debt | `CX-RS0012-L` / `GM-RS0020` | `OBS0041–43` / `CLM0008` |
| `RS0018` | `SIS_REP -> ADV` | `SC016` `[1996000, 2042000)` | Joyful sunlit runner calling `お姉ちゃん！` | Stage 1 warm luminous presence (ontology `OPEN`) | `CX-CS0018-L` (context) / `GM-RS0021` | `OBS0043` / `CLM0009` |
| `RS0019` | `RIC+URA -> NTR` | `SC017` `[2096000, 2138000)` | `URA` notes leftover carrot & cheers brightly; `RIC` softly diagnoses `プレッシャー… だよね` | Complementary peer concern (emotional radar vs. sunny cheer) | `CX-RS0014-L` (pt), `CX-CS0045-L` / `GM-RS0022` | `OBS0045` / `CLM0003` |
| `RS0020` | `SUPPORTERS/CLASS -> NTR` | `SC017` `[2066000, 2171252)` | Shopping-district Derby posters, `必勝` omamori & hopeful community cheers | Affectionate goodwill inadvertently converting into heavy obligation | `CX-RS0014-L` / `GM-RS0022` | `OBS0045` / `CLM0003` |
| `RS0021` | `NTR+TMO -> ADV` | `SC018` `[2236000, 2348000)` | `NTR` offers water bottle & regret-free race; `TMO` & `NTR` extend joint palms at sunset inviting `ADV` into shared Classic rivalry | Explicit triadic invitation to shared competitive meaning | `CX-RS0015-L`, `CX-RS0017-L` / `GM-RS0002`, `GM-RS0011` | `OBS0046` / `CLM0013` |
| `RS0022` | `ADV -> NTR+TMO` | `SC016`, `018` `[1908000, 2385000)` | Privately appraises `TMO` (`実力は侮れない`) & `NTR` (`少しまぶしい`) at camp; thanks `NTR` for water; blushes pink at sunset palms, crinkles bottle (no visible crease), rejects (`私には関係ない`), yet holds same bottle at night (`私は独りでいい`) | Visibly tempted yet actively re-enforces chosen isolation; private regard contradicts public dismissal | `CX-RS0013-L`, `CX-RS0016-L`, `CX-RS0018-L`, `CX-RS0047-L` / `GM-RS0005`, `GM-RS0010` | `OBS0042, 046–47` / `CLM0008` |
| `RS0023` | `ADV -> NTR+TMO` | `SC020` `[2661000, 2765000)` | Mid-Derby spontaneous surge `勝ちたい！この2人に` (`私だって！`) | Genuine breakthrough of rival joy prior to winning | `CX-CS0021-L` (no `CX-RS`) / `GM-RS0010`, `GM-OBS0044` (`GM-RS0005` flash) | `OBS0049–50` / `CLM0007` |
| `RS0024` | `TMO -> ADV` | `SC021` `[2810500, 2819500)` | Silently absorbs 3rd place, lifts dry composed smile & applauds `ADV` | Gracious rival recognition without bitterness | `CX-OBS0066` (no `CX-RS`) / `GM-RS0011` | `OBS0051` / `CLM0012` |
| `RS0025` | `OKT -> NTR` | `SC021` `[2865500, 2885000)` | Pulls cap over eyes with both hands, murmurs `よくやったぞ` | Concealed grief and unconditional validation of complete effort | `CX-CS0022-L` (context) / `GM-RS0014` | `OBS0052` / `CLM0005` |
| `RS0026` | `SIS_REP -> ADV` | `SC022` `[2900564, 2913250)` | Shadow-eyed accusation `私を忘れるくらい` inside `3.00 s` iris reflection | Stage 2 punitive guilt interrogator (`OPEN` ontology) | `CX-RS0041-L` / `GM-RS0021` | `OBS0053` / `CLM0009` |
| `RS0027` | `ADV -> SIS_REP` | `SC022` `[2921000, 2948500)` | Crumples shirt over heart (`あなたのための心臓なのに… 忘れた`) | Self-condemning guilt converting Derby joy into betrayal | `CX-CS0023-L` (no `CX-RS`) / `GM-RS0020` | `OBS0053` / `CLM0008` |
| `RS0028` | `NTR -> OKT` | `SC023` `[2990000, 3053000)` | Misreads `OKT`'s rest order as exasperation; defies it hauling tractor tires | Counterexample to effortless harmony: mutual miscommunication under stress | `CX-CS0024-L` (no `CX-RS`) / `GM-RS0012` | `OBS0054` / `CLM0005` |
| `RS0029` | `ADV -> CRN` | `SC024` `[3080000, 3091125)` | Shouts `来ないで！` (zero contact -> phone drop), gasps `あっ`, **speaks `撮らないから` onscreen in lip-sync** before walking away | Guilt-edged boundary enforcement refusing Curren's photo invite (overturns `GM CR OBJ002`) | `CX-RS0022-L` / `GM-RS0017` / `BF2-B10` | `OBS0055–56` / `CLM0016` |
| `RS0030` | `CRN -> ADV` | `SC024`, `026` `[3084625, 3380836)` | Drops phone from startle, lets `ADV` go silently; keeps midnight vigil whispering `アヤベさん 壊れちゃう…` | Respects boundary immediately while deepening quiet alarm & care | `CX-RS0023-L` / `GM-RS0016` | `OBS0055–56, 059` / `CLM0016` |
| `RS0031` | `NTR -> CLASS/SUPPORTERS` | `SC021`, `025` `[2854000, 3195000)` | Post-Derby laments inability to win despite everyone's support (`SC021`); at remade banner left hand clenches sharply (`3176.17 s`), forces loud cheer collapsing to hushed dread once alone | Expectation experienced as suffocating debt mask | `CX-RS0019-L`, `CX-CS0024-L` / `GM-RS0023` | `OBS0052, 057` / `CLM0003` |
| `RS0032` | `RIC+URA -> NTR` | `SC025` `[3277000, 3319000)` | `URA` `ふがいあったよ！` + accidental pressure; `RIC` stuffs chocolate-carrot skewer into `URA`'s mouth & offers sparklers | Tactful peer protection (`RIC`) vs. affectionate obliviousness (`URA`) | `CX-RS0021-L` / `GM-RS0022` | `OBS0058` / `CLM0003` |
| `RS0033` | `NTR -> RIC+URA` | `SC025` `[3305000, 3315000)` | Politely but stiffly refuses sparklers (`明日の準備があるので`) and hurries off | Self-isolation driven by guilt-burdened training obligation | `CX-CS0024-L` (no `CX-RS`) / `GM-RS0023` | `OBS0058` / `CLM0003` |
| `RS0034` | `SIS_REP -> ADV` | `SC026` `[3349000, 3364480)` | Warm affectionate praise (`よかったね… すごく楽しそうだった… だから 私ね…`) | Stage 3 approving voice truncated mid-phrase before Kikuka | `CX-RS0042-L` (`R0018-R`) / `GM-RS0021` | `OBS0059` / `CLM0009` |
| `RS0035` | `ADV -> SIS_REP` | `SC026` `[3364420, 3380000)` | Physically overlaps sister's `ね` with zero silent gap crying `ごめんね` | Guilt reflex actively prevents `ADV` from hearing sister's blessing | `CX-OBS0075` (no `CX-RS`) / `GM-RS0020` | `OBS0059` / `CLM0009` |
| `RS0036` | `OKT -> NTR` | `SC023`, `026`, `028` `[3006000, 3837000)` | Halts risky drills; singular bare `お前` (`PGS 918`) -> kids' clinic -> rose-shore cap pinch, warm overlap `応援するさ！`, causal `から`, shoulders, left-thumb tear wipe, head rest | Pivotal mentorship breakthrough dismantling worthiness fallacy (non-romantic; `CX R-04` persistence nuance) | `CX-RS0024-L` (`R-04`) / `GM-RS0014` | `OBS0054, 059, 061` / `CLM0005` |
| `RS0037` | `NTR -> OKT` | `SC028` `[3665000, 3837000)` | Drops cheer mask, confesses terror (`資格、ありません！`), weeps unrestrainedly in `OKT`'s care | Restored trust permitting vulnerability without shame | `CX-RS0025-L` / `GM-RS0012` | `OBS0061` / `CLM0004–05` |
| `RS0038` | `TMO -> ADV` | `SC027` `[3485000, 3501000)` | Grave low-register observation (`彼女はあまりにも危うい`) from afar, yet never intrudes directly | Empathetic perception paired with explicit relational non-intervention boundary | `CX-RS0048-L` / `GM-RS0011` | `OBS0060` / `CLM0011` |
| `RS0039` | `NTR -> SUPPORTERS` | `SC029` `[3900000, 3969500)` | Joyfully eats whole grilled carrot, declares escalating `頑張ります` x3 amid warm laughter | Reciprocity healed from crushing debt back into shared joy | `CX-CS0029-L` (no `CX-RS`) / `GM-RS0023` | `OBS0062` / `CLM0004` |
| `RS0040` | `SIS_REP -> ADV` | `SC030` `[3979976, 3993740)` | Sweet casual voice over dead silence: `でも お姉ちゃんの脚は 菊花賞までで…` | Chillingly gentle prophecy (or psychic self-softening rival #3) | `CX-RS0043-L` / `GM-RS0021` | `OBS0063` / `CLM0009` |
| `RS0041` | `NTR -> ADV` | `SC031` `[4134000, 4153107)` | Switches to **`あなた` + plain `勝負がしたい`** in Kyoto tunnel after GII loss | Moves from deferential junior to direct equal challenger | `CX-RS0027-L` / `GM-RS0002` | `OBS0065` / `CLM0013` |
| `RS0042` | `ADV -> NTR` | `SC031` `[4157500, 4170124)` | Electric cyan-blue eye flame + hard music cut: `あなたの走りなんて どうでもいい / 私は ただ勝つだけ` | Deliberate cold hostility erecting barrier to protect fatalistic isolation | `CX-RS0028-L` / `GM-RS0006` | `OBS0065` / `CLM0013` |
| `RS0043` | `TMO -> NTR` | `SC032`, `034` `[4350000, 4870000)` | Playful cold-can prank -> grand Overlord speech -> tender closing question (`君には行くべき道が見えていないのかな`); Kikuka tunnel back-slap -> warm calm reassurance | Catalysts of peer self-authorship without imposing solutions | `CX-RS0029-L` / `GM-RS0009` | `OBS0066, 072` / `CLM0011` |
| `RS0044` | `NTR -> OKT & OKT -> NTR` | `SC032`, `034` `[4298000, 4828300)` | `OKT` offers `最善` long-spurt tactic; `NTR` counters requesting `私らしい走り`; `OKT` honors athlete autonomy (`だから俺はお前さんのトレーナーになったんだ`) | Culminating collaborative parity: mentor surrenders tactical control to honor athlete identity | `CX-RS0032-L`, `CX-RS0033-L` / `GM-RS0013`, `GM-RS0015` | `OBS0066, 071` / `CLM0005–06` |
| `RS0045` | `NTR -> ADV` | `SC033` `[4542000, 4713000)` | Contact #1 (`20.25 s`, violently slapped away) -> persists via Contact #2 (`72.38 s`, two-on-one hold, `あなた` x2 / `アヤベさん` x11, plain `走りたい` x2) -> gently initiates release & modest bow | Fierce rival-care devotion creating unresolved ethical tension (persistence after explicit refusal != consent; `CX L-REC09`) | `CX-RS0030-L` (`L-REC09`) / `GM-RS0003` | `OBS0067–68` / `CLM0014` |
| `RS0046` | `ADV -> NTR` | `SC033` `[4602875, 4710125)` | Violently slaps Contact #1 crying `あなたは まぶしすぎるの / 星が見えなくなってしまう / 私に構わないで もう二度と`; stays completely passive/still during Contact #2 (`私には必要ない そんなもの`) | Unmistakable emotional impact beneath verbal denial, yet zero affirmative physical reciprocity in courtyard | `CX-RS0031-L` / `GM-RS0006` | `OBS0067–68` / `CLM0014` |
| `RS0047` | `SIS_REP <-> ADV` | `SC035`–`036` `[5194940, 5445000)` | `15.50 s` open fingertip-to-fingertip tent; sister affirms rival joy (`運命は私が持っていくから`) & vanishes cleanly; `ADV` later thanks skyward (`ありがとう / これから もっと頑張るから / 見ていてね`) | Stage 4 release & future-effort ownership (`CX R-05b`); ontology remains `OPEN` | `CX-RS0034-L`, `CX-RS0035-L` (`R-05b`) / `GM-RS0020`, `GM-RS0021` | `OBS0075, 078` / `CLM0009–10` |
| `RS0048` | `ADV -> NTR` (recalled) | `SC035` `[5261000, 5288208)` | Reused reverb-processed courtyard vocal stems of `NTR` (`env_corr 0.54–0.85`) propel `ADV` back into sunlit Kyoto turf | Confirms `NTR`'s earlier persistence catalyzed `ADV`'s turn toward present-tense rivalry | `CX-CS0039-L` / `GM-RS0006` / `BF3-B19.4` | `OBS0075` / `CLM0013–14` |
| `RS0049` | `CRN -> ADV` (triad photo) | `SC036` `[5473167, 5489500)` | `CRN` sheds unwiped silent tears (`5474.8–5477.8 s`), lifts smartphone capturing triad photo (`ADV` folded arms, small blushing smile) | Quiet relieved closure of roommate-witness axis | `CX-RS0040-L` / `GM-RS0016` | `OBS0080` / `CLM0016` |
| `RS0050` | `TMO <-> NTR <-> ADV` | `SC036`–`037` `[5449945, 5688000)` | `TMO` onscreen gracious `今回は完敗だ`; off-screen huddle -> triad photo (`ADV` folded arms); unscored backstage 3-boot huddle + `7.83 s` 3-way fist bump (`TMO` initiates, `NTR` `負けませんから`, `ADV` `私だって`); Winning Live triad staging | Genuine asymmetric triad solidarity preserving each individual's distinct temperament (bounded by `MODERATE` franchise-convention rival) | `CX-RS0036-L`, `CX-RS0037-L` / `GM-RS0003`, `GM-RS0006`, `GM-RS0008`, `GM-RS0009`, `GM-RS0010`, `GM-RS0011` | `OBS0079–83` / `CLM0013, 015, 024` |
| `RS0051` | `NTR -> TMO` *(bounded backfill)* | `SC011`, `013`, `018`, `032` `[1137000, 4477000)` | Affectionate `オペラオーちゃん` + polite `です/ます`; acknowledges `TMO`'s accumulated work before Satsuki Sho, praises `TMO`'s Satsuki win immediately after own 3rd-place defeat, shares sunset drink, and takes `TMO`'s vending-machine question seriously | Buoyant peer friendship & sincere competitive respect surviving unwanted defeat; graduates to nose-to-nose Kikuka parity (`RS0050`) | `CX-RS0045-L`, `CX-RS0046-L` / `GM-RS0007` | `OBS0031, 037, 046, 066` / `CLM0011, 013` |
| `RS0052` | `CLASS -> NTR` *(bounded backfill)* | `SC025` `[3152000, 3190000)` | Classmates voluntarily remake the cheering banner recalling `NTR`'s earlier notebook help while brightly predicting the next race will go well | Genuine reciprocal peer goodwill—counterevidence to coercive community; pressure arises from `NTR`'s debt-bound uptake (`RS0031`), not classmate malice | `CX-RS0020-L` / `GM-RS0022` | `OBS0057` / `CLM0003` |
| `RS0053` | `SUPPORTERS -> NTR` *(bounded backfill)* | `SC029` `[3842000, 3949000)` | Shopping-district supporters host surprise summer BBQ before any compensatory win, explicitly declaring `俺たちはただトプロが好きなんだ` while retaining warm race hopes | Direct community affection decoupled from winning; heals `NTR`'s worthiness crisis without abolishing future aspiration | `CX-RS0026-L` / `GM-RS0022` | `OBS0062` / `CLM0004` |
