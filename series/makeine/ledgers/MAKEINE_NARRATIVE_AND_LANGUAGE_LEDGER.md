---
title: "Makeine — Narrative form, language and disclosure"
artifact_id: MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER
artifact_type: narrative_and_language_ledger
series: makeine
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: false
authority_generation: MAKEINE-NOVEL-RUN-01
source_boundary: "MK-NOVEL-RUN-01: V01 accepted (MK-LN-V01 s001-s041)"
canonical_home: series/makeine/ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md
created: 2026-12-01
last_updated: 2026-12-03
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
---

# Makeine — Narrative form, language and disclosure

## Responsibility and present state

Accumulate prose-form, Japanese-language and disclosure evidence that would be lost in a plot-only account. **Records: 14 (`MK-NL-0001`–`MK-NL-0014`, `V01` accepted baseline).** Every linguistic, formal, and visual observation below is keyed to directly verified `MK-LN-V01` text/image components.

## Record schema

| Field | Required meaning |
| --- | --- |
| `record_id`, `source_stream`, `unit` | Stable observation group and actual medium/source boundary |
| `speaker`, `addressee`, `focalizer` | Who speaks, hears, perceives or narrates; unresolved attribution stays unresolved |
| `event_time`, `telling_time`, `disclosure_order` | Story occurrence, retrospective telling and first disclosed position |
| `knowledge_access` | What the narrator, participant and bounded reader can each know |
| `text_anchor`, `locator` | Brief diagnostic Japanese wording and exact evidence route; translation identified as an aid |
| `form` | Syntax, diction, framing, pacing, ellipsis, withholding, narrative distance, comic setup/response or other evidenced technique |
| `written_register` | Pronouns, address, honorifics, politeness, idiom, humor and differences by audience or pressure |
| `image_observation` | Separately inspected illustration, its placement and source component; no inferred motion or off-page event |
| `function` | Labeled interpretation of what the formal choice does, with competing readings |
| `state_effect` | Consequence for a character, relationship, claim or reader expectation |
| `evidence_ids`, `claim_ids`, `limits` | Source traceability, current claim state and uninspected/ambiguous evidence |

## Distinctions to retain

Track a narrated fact separately from a narrator's evaluation, a remembered event, a character's quoted claim and a withheld or inferred motive. Restricted viewpoint is not proof of deception or unreliability. A joke's explicit wording, its target, its timing on the page and its possible defensive function are separate propositions.

Preserve lexical ambiguity and untranslatable pragmatic differences with short Japanese anchors and alternatives. Translations, OCR and extraction are derivatives whose defects can resemble interpretive ambiguity. Resolve the source before attributing a strange wording to the author or character.

Written register can support speech-style constraints; it cannot establish actor timbre, accent, breath, pitch or delivery speed. Anime performed evidence goes to the later performance ledger after verified inspection. A coincidentally similar phrase across two media does not give the novel a performed voice.

Illustrations can frame a scene, characterize appearance or create textual tension. Classify promotional covers, later-story color pages and other revealing material before exposure. State what the image depicts and what the prose does or does not establish. The source component's disclosure placement, not its location at the front of an EPUB, controls prospective use.

## Update rule

Capture recurring formal mechanisms and diagnostic exceptions, without turning every line into a separate ledger row. Integrate timing/knowledge issues with the [claim and disclosure ledger](MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md), and retain person-specific speech evidence in the [character ledger](MAKEINE_CHARACTER_STATE_LEDGER.md). Material formal or linguistic disagreements require source-aware review and remain open if the witness does not resolve them.

---

## Narrative, Linguistic & Visual Framing Records (`NOVEL` — `V01` Baseline)

| Record ID | Unit / Stream | Focus & Focalizer / Speaker | Verified Anchors & Locators | Formal / Linguistic / Visual Mechanism & Function | Evidence / Claims |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MK-NL-0001` | `V01` / `NOVEL` | Asymmetric 1st-person reliability (Nukumizu Kazuhiko) | `足はブルブル震え` (`[s014:p0083]`); `ああ、俺もこんな恋がしたい` (`[s012:p0006]`); `俺が八奈見を一方的に堕とすだけだ` (`[s034:p0098]`); `普通に出来るはずのことを` (`[s034:p0005]`) | Outward concrete perception is acutely accurate while social self-evaluation is systematically biased downward; defensive `背景キャラ` armor masks real yearning for ordinary connection. | `MK-EV-000002`, `000004`, `000021` / `MK-CL-000001` |
| `MK-NL-0002` | `V01` / `NOVEL` | Verified negative meta-lexicon audit (Narration & Dialogue) | `背景キャラ` (`[s014:p0092]`), `観察者` (`[s018:p0068]`), `ボッチ` (`[s026:p0052]`), `負けヒロイン` (`[s014:p0030]`), `メインヒロイン` (`[s012:p0119]`), `正ヒロイン` (`[s014:p0064]`), `幼馴染か、泥棒猫か` (`[s022:p0218]`) | **Confirmed absence:** `モブ` = 0 and `勝ちヒロイン` = 0 across all of `MK-LN-V01`. V01 frames social distance through `背景`/`観察者`/`ボッチ` and winning-role foils through `メインヒロイン`/`正ヒロイン`. | `MK-EV-000024` / `MK-CL-000002` |
| `MK-NL-0003` | `V01` / `NOVEL` | Ruby taxonomy & JIS2004 gaiji `𠮟` (`00012.jpeg`) | `美《う》味《ま》い` vs. `美《お》味《い》しい`; `悦《よろこ》び` (`[s027:p0016]`); `忖《そん》度《たく》` (`[s022:p0122]`); `お𠮟り` (`[s022:p0249]`), `𠮟ってもらう` (`[s024:p0016]`) | Zero punning *gikun* glosses; ruby encodes register contrasts, semantic/tonal shading, club-fiction pastiche, and authentic Higashi-Mikawa toponyms (`豊橋`, `渥美線`, `白谷海水浴場`). Inline image `00012.jpeg` verified as `𠮟`. | `MK-EV-000009`, `000024` / `MK-CL-000002` |
| `MK-NL-0004` | `V01` / `NOVEL` | Four-chapter structural permutation & Ch. 4 mirror | `～１敗目～` (`[s012]`), `～２敗目～` (`[s020]`), `～３敗目～` (`[s028]`), `～４敗目～　負けヒロインを覗く時…` (`[s034:p0001]` echoing `[s018:p0071]`) | Three-way permutation of `幼馴染`: Anna loses to transfer student → Lemon loses pre-race to cram-school peer → **inversion:** 10-year childhood friend Koto *wins* while junior Komari loses → Ch. 4 flips the mirror onto Kazuhiko's comic "defeat" into friendship. | `MK-EV-000003`, `000014`, `000018`, `000023` / `MK-CL-000003` |
| `MK-NL-0005` | `V01` / `NOVEL` | Embedded `文芸部活動報告` formal mirrors (Koto, Komari, Tamaki, Kazuhiko, Anna) | Koto `待つ身がつらいかね…` (`[s024:p0084]`–`[s024:p0115]`); Komari `あやかし喫茶…` (`[s030:p0225]`–`[s030:p0274]`); Tamaki creed (`[s030:p0310]`–`[s030:p0315]`); Kazuhiko `初恋通りの半端モノ` (`[s032:p0016]`); Anna (`[s030:p0421]`) | Embedded club drafts function as emotional displacements: Koto's title echoes her 10-year vigil (`[s030:p0819]`), Komari's `狭間の町` café projects sanctuary/belonging, Tamaki's sermon masks Christmas hurt, and Kazuhiko's anti-isekai pivot marks participant entry. | `MK-EV-000012`, `000017`, `000019` / `MK-CL-000003` |
| `MK-NL-0006` | `V01` / `NOVEL` | Third-person Intermissions 1–3 epistemic counterweights | Intermission 1 (Anna `[s019:p0001]`–`[s019:p0020]`), Intermission 2 (Konuki `[s027:p0001]`–`[s027:p0049]`), Intermission 3 (Shikiya `[s033:p0001]`–`[s033:p0034]`) | Each third-person limited shift corrects a concrete blind spot of Kazuhiko's 1st-person horizon: expired white sauce & sparse fridge (`s019`), undetected voice recorder + Lemon's 9 PM sprint + Konuki's teacher care (`s027`), Kaju's public mastery & `赤飯` origin + Shikiya's sharp mind (`s033`). | `MK-EV-000007`, `000015`, `000020` / `MK-CL-000003` |
| `MK-NL-0007` | `V01` / `NOVEL` | Debt ledger, food register & simultaneous farce/pathos | Balance `¥3,617→¥3,267→¥2,867→¥2,367→¥1,867→¥2,867→¥0` (`[s018:p0005]`–`[s034:p0204]`); BBQ flip/singed hair (`[s030:p0563]`); sizzling horumon (`[s030:p0593]`); choking mid-speech (`[s034:p0413]`) | Running debt scaffolds cross-caste daily lunches until unilateral zeroing exposes the deeper bond; absurd background blocking coexists with—or abruptly drops silent before (`[s014:p0083]`, `[s024:p0302]`, `[s030:p0912]`)—raw heartbreak. | `MK-EV-000004`, `000013`–`000014`, `000018`–`000019`, `000021`–`000022` / `MK-CL-000003`, `000005` |
| `MK-NL-0008` | `V01` / `NOVEL` | Written register — Kazuhiko & Yanami Anna | Kazuhiko: `俺`/`自分`/`お兄ちゃん`, `ゼンゼンキヅカナカッタヨ` (`[s012:p0057]`) vs. `武士の情けだ` (`[s012:p0039]`). Anna: `そういうとこだよ温水君` (`[s022:p0134]`→`[s038:p0047]`, precursor `[s018:p0363]`), mock-stiff `コンセンサスを取ってください！` (`[s036:p0015]`), flat `……そう` (`[s034:p0261]`), raw `勝手に幸せになっちまえ！` (`[s036:p0001]`) | Kazuhiko's fluent interior tsukkomi contrasts with awkward spoken hedging; Anna's playful feminine baseline flips cleanly to ironic `です/ます`, icy brevity, or unvarnished rough imperatives under emotional pressure. | `MK-EV-000003`, `000008`, `000021`–`000023` / `MK-CL-000002` |
| `MK-NL-0009` | `V01` / `NOVEL` | Written register — Komari Chika tri-channel contrast | Spoken `わ、わっ、わたし` (`[s014:p0307]`), `反省しろ` (`[s022:p0374]`); phone `『三島、太宰の順が正しい』` (`[s016:p0019]`), `『童貞の妄想か』` (`[s032:p0106]`); zero-stutter speech `はい。タイトル、そのままで` / `中身も、分けない` (`[s032:p0040]`–`[s032:p0042]`) | Stuttering aloud vs. imperious zero-stutter phone text & atmospheric fiction; complete disappearance of speech stutters marks moral/artistic resolve post-rejection. | `MK-EV-000005`, `000010`, `000019` / `MK-CL-000008` |
| `MK-NL-0010` | `V01` / `NOVEL` | Written register — Lemon vs. Chihaya foil | Lemon: `あたし`, `ぬっくん` (`[s020:p0111]`), `光希` + `～じゃん`, faculty `です/ます` (`なにか、摑めそうなんです` `[s027:p0042]`). Chihaya: `光希さん` + `です/ます` (`[s018:p0099]`, `[s022:p0197]`–`[s022:p0202]`). | Contrasts Lemon's kinesthetic casual intimacy with Chihaya's calm, respectful boyfriend register (`光希さん` + `です/ます`); Lemon's Intermission 2 politeness reflects both faculty addressee (`小抜先生`) and sober resolve. | `MK-EV-000008`, `000015`, `000025` / `MK-CL-000002`, `000011` |
| `MK-NL-0011` | `V01` / `NOVEL` | Written register — Kaju code-switch & Shikiya interior gap | Kaju: domestic `佳樹`/`お兄様`/`弁当オプション` (`[s018:p0321]`) vs. public `兄`/`温水佳樹と申します` (`[s033:p0022]`, `[s033:p0034]`) + lone slip `えっちぃ……` (`[s033:p0016]`). Shikiya: spoken `経費……節減……` (`[s022:p0356]`) vs. zero-ellipsis interiority (`[s033:p0005]`–`[s033:p0012]`). | Proves Kaju's domestic brocon diction is deliberate situational performance (distinct yet permeable) and Shikiya's halting speech reflects low-energy delivery rather than slow cognition. | `MK-EV-000005`, `000010`, `000020` / `MK-CL-000009`, `000010` |
| `MK-NL-0012` | `V01` / `NOVEL` | Contextual attribution trap resolved (`[s036:p0126]`) | `いや、心は半分取られたかもしれないな` (`[s036:p0126]`), anchored by `[s036:p0078]` (`ついつい惚れそうになる`) and `[s036:p0121]`–`[s036:p0132]` (Komari's BL gleam over `あいつ` = Sousuke) | Refers strictly to **Hakamada Sousuke's** riajuu charisma as dry irony fueling Komari's BL imagination—**never** to Yanami Anna. | `MK-EV-000023` / `MK-CL-000002` |
| `MK-NL-0013` | `V01` / `NOVEL` | Acoustic rumor causality across chapters | Kazuhiko `結婚してくれ！` (`[s018:p0020]`) + roleplay `じゃあ二人きり、だな` (`[s018:p0351]`) → Sousuke's rumor report (`結婚してくれとか二人きりがどうとか` `[s034:p0329]`) | Visually shielded emergency stairs (`[s014:p0197]`) prove acoustically porous, turning private heartbreak comedy directly into Ch. 4's gossip catalyst. | `MK-EV-000006`, `000022` / `MK-CL-000014` |
| `MK-NL-0014` | `V01` / `STILL_IMAGE` & `PARATEXT` | Direct visual framing across 19 unique V01 images (`s001`–`s037`) | `s001`/`s003`/`s009` Yanami cover; `s004`–`s005` 4-ribbon uniforms + Kaju sailor uniform; `s006` vs. `s029` (`[s028:p0060]` lace-up); `s010` 10-char roster; `s021` topless Lemon (`[s020:p0127]`); `s023` Komari blush counterpoint (`[s024:p0004]`); `s025` tragicomic layering; `s031` sparkler tear; `s035` cropping Sousuke's face; `s037` straight confession split-panel | Imigimuru's plates selectively heighten irony (`s013`, `s015`, `s025`, `s037`), isolate emotional truth (`s031`, `s035` cropping Sousuke), and gently undercut Kazuhiko's self-doubt (`s023` showing Komari's shyness beneath `#MeToo案件`). Paratext `s010` excludes all four outside/winning romantic leads. | `MK-EV-000001`, `000008`, `000010`, `000014`, `000016`, `000019`, `000022`–`000023` / `MK-CL-000004` |
