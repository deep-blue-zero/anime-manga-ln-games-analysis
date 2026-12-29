# Crew A — Deliverable A: Source and execution manifest (FINAL; frozen at F, 2026-12-05 — see `07_freeze/`)

Audit: Makeine cross-provider analytical audit, PR777 reconciliation target, **Crew A (independent primary-source reading)**.
Crew-A identifiers carry no canonical repository authority. Workspace (as instructed):
`<CREW_A_WORKSPACE>`. No repository artefact was modified.

## 1. Methodological reference (bounded, pre-analysis)

- Repo `deep-blue-zero/anime-manga-ln-games-analysis`, revision `5cf01b46786e158a9b56fe88e966d64a9da12aac`
  (2026-12-03 14:13:32 -0500, "Merge pull request #775 … gakuen-idolmaster"). Fetched by SHA into an existing local
  checkout's object store (`<LOCAL_REPOSITORY_CHECKOUT>`, no working-tree change) and exported with
  `git archive <SHA> <bounded paths>` to `00_reference_snapshot/`.
- Exported paths only: `AGENTS.md`, `governance/AGENT_ROUTING.md`, `governance/analytical-methods/GENERIC_NOVEL_ANALYTICAL_METHOD.md`,
  `GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md`, `governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md`,
  `MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md`, `series/makeine/**` (bootstrap: method, synthesis architecture,
  reconstruction spec, transaction protocol, source register, current-state map, bootstrap manifest, empty-schema ledgers).
- Read in full by coordinator: source register, current-state map, analytical method, reading-transaction protocol.
  Skimmed (headings / targeted lines): synthesis architecture, reconstruction spec, reasoning policy. The pre-analysis
  ledgers contain schemas and zero records only.
- Not accessed: PR #777 or any branch/commit after 5cf01b4 touching Makeine; current `series/makeine`; the canonical
  character index; Crew B workspace (its directory name `PR777/Crew-B` was seen in one `ls` listing, contents never listed).

## 2. Witness inventory (all 26 EPUB packages + administrative files; SHA-256 of bytes)

Source collection root: `<MAKEINE_SOURCE_ROOT>` (not modified).

| Key | Package (relative path) | Bytes | SHA-256 | Spine | Prose chars* | Disposition |
|---|---|---|---|---|---|---|
| V01 | Main Series/…Volume 01 [Japanese].epub | 4171888 | aaff4ffe1556532fa458578f50f4c9b5a46ba1070c1e725f43fb42994c2b3c6f | 52 | 113294 | ADMITTED (U01) |
| V02 | Main Series/…Volume 02 | 6235383 | fc9da80500b676cf3bd276b3442f9442852a646caaab89b7568689a4628f44f8 | 52 | 104587 | ADMITTED (U02) |
| V03 | Main Series/…Volume 03 | 2443491 | 44460299381d014a10fd01df7ce98606da4795a4dc3aa8cbb2934ee9b123d68c | 54 | 124720 | ADMITTED (U03) |
| V04 | Main Series/…Volume 04 | 2060698 | 253185308cf343f92675460795f725d7fda9ad50e714502937c0916250986a2c | 50 | 118406 | ADMITTED (U04) |
| V05 | Main Series/…Volume 05 | 5095667 | 5da570b24be106ba0a0416180ce669c9702d5cc20f4fb0c6f69d4ea311e2b168 | 4 | 115937 | ADMITTED (U05) — degraded witness, see §5 |
| V06 | Main Series/…Volume 06 | 3254352 | 1cfbac2f321f00620fdcfc6934e32c5a67fa7155da17d66f2cf5ec0b7c7eef4f | 51 | 122393 | ADMITTED (U06) |
| V07 | Main Series/…Volume 07 | 4055655 | 268714d37200d0e974e0aa6c09805878505365aad047bc063f3eb0a180984faf | 56 | 124610 | ADMITTED (U07) |
| V08 | Main Series/…Volume 08 | 12587007 | a3003266cb0a31b40e780b55218dd33f8976c5b87b4db53abb1cbe1d744c3d69 | 56 | 113648 | ADMITTED (U09) |
| V08_5 | Main Series/…Volume 08.5 | 10906909 | 1fc31fb0980f8afed99b0138d118480d67c01766eeb303af567dfae29f7a34b6 | 59 | 110597 | ADMITTED (U10) |
| V09 | Main Series/…Volume 09 | 14224741 | edb673d25b094305b612c9492fc8994a372a624e83d1337210763d6f3076c9ff | 57 | 118564 | ADMITTED (U12) |
| SSS | Short Stories/…SSS | 5863856 | 3450c59e2c3ce6222c706b111b718127e2b1ffd70ee03736586177634fecc055 | 108 | 83791 | ADMITTED (U08) |
| BW-V01 | BOOKWALKER Bonuses/…Volume 01 - BOOKWALKER Bonus | 663037 | 8bd08c71526ae4c97977b8e3571d661e8d31e13c85226975b5240f605a6580e8 | 3 | 3391 | ADMITTED (U01 sub-unit); collected in SSS (variant) |
| BW-V02 | …Volume 02 - BOOKWALKER Bonus | 512365 | 90e733026f769ce62d5d908d1004183589154724bd1aea83fdbff6d1bfe177ab | 3 | 2733 | ADMITTED (U02 sub); collected in SSS |
| BW-V03 | …Volume 03 - BOOKWALKER Bonus | 902184 | c2aa71f08af2063a7bdd6bf1ec543efc18e864840df6291b54197706f5873dc3 | 3 | 2947 | ADMITTED (U03 sub); collected in SSS |
| BW-V04 | …Volume 04 - BOOKWALKER Bonus | 794105 | bb290c5ccb3ae35a822647354b9b30ee770fcf314ef2958021f3cc13cef70bbc | 3 | 5472 | ADMITTED (U04 sub); collected in SSS |
| BW-V05 | …Volume 05 - BOOKWALKER Bonus | 903800 | ddd88730cff6bf3d99a4d361a1b84d4bad8302309e81264d203c93dfd6db6747 | 3 | 3996 | ADMITTED (U05 sub); collected in SSS |
| BW-V05-ALT | Archives/Alternate Packages/…Volume 05 - BOOKWALKER Bonus | 714971 | 171513868f435656bf2b346232560d32ff77f5147da444a7762bd7f6872b5f09 | 3 | 3996 | DUPLICATE of BW-V05 (identical normalized text hash 667638d0…); not read separately |
| BW-V06 | …Volume 06 - BOOKWALKER Bonus | 836849 | bb49cd0eaded5b2dab02ae69551b75e2eb405af9602c1de07c6fcc9ca4f4f5bf | 3 | 3991 | ADMITTED (U06 sub); collected in SSS |
| BW-V07 | …Volume 07 - BOOKWALKER Bonus | 767003 | e3346756cb418d2bb39b255ed6de355ddef0e101b9f65dfb934d5150b38c451f | 3 | 4319 | ADMITTED (U07 sub); NOT collected in SSS/V08.5 |
| BW-SSS | …SSS - BOOKWALKER Bonus | 757095 | 77c2d4fea93a0cad9540354c647f811208cc59b270897f0eb8b54886f88277e2 | 3 | 4319 | DUPLICATE of BW-V07 (identical normalized text hash 9df42c00…) |
| BW-V08 | …Volume 08 - BOOKWALKER Bonus | 738099 | 2682f1e41d930a4bc864dcd0da84119dd70f958e4a1c117d130ab7341b152b81 | 3 | 3982 | ADMITTED (U09 sub); unique |
| BW-V08_5 | …Volume 08.5 - BOOKWALKER Bonus | 507143 | 0f5a166d6058bd64d55b25a75cd6bd2b67dbe0220b334d181214c1b0cdf0a5cf | 3 | 11652 | ADMITTED (U10 sub); unique |
| BW-V09 | …Volume 09 - BOOKWALKER Bonus | 432192 | 696a2b924e8136285b7c981e0d3410ac9ac6673a11ad893cecb84dca6861b892 | 3 | 7201 | ADMITTED (U12 sub); unique |
| BW-ARTWORKS | …ARTWORKS - BOOKWALKER Bonus | 494830 | a85912df3dd968ffd549c65e79d990938209d552b53536eae46b2c17f793d23c | 3 | 2757 | ADMITTED (U11) — prose short story by 雨森たきび; unique |
| REF-ARTWORKS | Companion Books/…Imigimuru ARTWORKS | 41287722 | 7a85b2868a9997cbd2bd62b3f1ce5edf2cdccc888f823d5a0ca96b0a7756beda | 126 | 0 (image-only) | COMPONENT CLASSIFICATION ONLY (U11); illustrations/commentary = PARATEXT |
| REF-ANIME-GUIDE | Companion Books/…Official Anime Guide | 47316449 | 3241802851542967c026d59271be7f6f9d3ea1c77b7a4039231492d661b3b39d | — | — | EXCLUDED by assignment; never opened or extracted |

*Prose chars = non-whitespace characters of body text excluding ruby readings, per `tools/verify_coverage.py`.

Administrative files (read: AUDIT_REPORT only; others hashed, not relied upon):
AUDIT_REPORT_2026-11-30.md 7662f7a6…1a4a · CALIBRE_IMPORT_2026-11-30.md 43903437…6f · audit_manifest_2026-11-30.json 542363b5…51ac ·
calibre_import_manifest_2026-11-30.json 2d2357cf…3f92 · drive_propagation_manifest_2026-11-30.json 8f179235…0e35.

Bibliographic identity (from each witness's own colophon 底本 line, 小学館ｅＢｏｏｋｓ / ガガガ文庫, 雨森たきび, illus. いみぎむる):
V01 2021-07-26 · V02 2021-11-23 · V03 2022-04-24 · V04 2022-10-23 · V05 2023-03-22 · V06 2023-12-23 · V07 2024-07-23 ·
SSS 2024-07-23 · V08 2025-05-24 · V08.5 2026-01-31 · ARTWORKS 2026-01-31 (image colophon, viewed) · V09 2026-07-22.
All first printings (初版第１刷) as 底本 of the e-book.

## 3. Extraction and locators (ROUTINE_FAST, deterministic scripts in `tools/`)

- `extract_epubs.py`: unzip, ZIP CRC test (all None = pass), OPF spine order, block-level paragraph segmentation, ruby
  rendered `base〘reading〙` (《》 are source characters — the text uses them, e.g. 《本日の貸付金残高：…》), images extracted.
- `verify_coverage.py`: for every spine item, the non-whitespace body text (ruby readings removed) equals the extracted
  text exactly — **100% match for every admitted unit** (first run showed a false deficit in V01 caused by the original
  ruby delimiter colliding with source 《》; delimiter changed and all units re-extracted and re-verified).
- `build_reading_copy.py`: compact reading copies `02_reading/<KEY>/partNN.txt`; locator `<KEY>:sNNN:pNNNN`
  (spine index : paragraph index within spine item). Reflowable — no print page numbers are asserted.
- `bw_sss_diff.py` → `03_concordance/bw_vs_sss_diffs.txt`.

## 4. Work-level concordance (see `03_concordance/CONCORDANCE.md`)

## 5. Known witness defects / limitations
- **V05**: converted (apparently print/PDF-derived) witness: 4 spine items; lines break at print-line positions
  (2882 of 6961 lines lack terminal punctuation vs ~2–4% in V04/V06); ruby readings detached as separate short lines;
  image names `index-NN_N.jpg`. Text content complete per coverage check; paragraphing and ruby placement unreliable.
- REF-ARTWORKS is image-only (fixed layout); any text in it is accessible only visually.

## 6. Participants and exposure — see §7 (appended as units run)

Coordinator / principal-of-record: Claude Opus 5.5 (`claude-opus-5-5`), Claude Code desktop, this session.
Latent exposure (honest record): the coordinating model has general training-data familiarity with Makeine — premise,
principal cast names and roles, and broad events of the 2024 anime season 1 and early volumes. Not blind.
Accidental exposure during preparation: while dating ARTWORKS, the coordinator viewed REF-ARTWORKS image i-zzza
(colophon) and i-0119 (author–illustrator interview page) which mentions illustrations from V2/V3/V4/V7/V8 (e.g. a V8
illustration of 天愛星 with cat ears; 志喜屋/天愛星 pairing) and the anime. Paratext; coordinator only; not passed to readers.
Headings (chapter titles) of V02–V09 and SSS/V08.5 tables of contents were printed to the coordinator's console during
component mapping. Not passed to reading participants beyond their own unit.

## 7. Exposure incidents (running log)
- EXP-01 (U08 specialist, agent aa9c4474f79266f57): a directory listing displayed BW-V07…BW-V09 filenames, and a ruby-count
  command touched those files (numeric counts only; no text displayed). BW-V07 was already admitted (U07). BW-V08/BW-V09 are
  later-horizon: exposure limited to existence/counts, no narrative content. Affected responsibility: none materially; noted.
- EXP-P01 (U08 principal, agent ad827623f1e03e874): an `ls` displayed BW-V07…V09 filenames; no text. Same disposition as EXP-01.
  Mitigation from U09 on: PARTICIPANT_BRIEF forbids listing `02_reading/` or `01_extraction/` roots.
- EXP-C02 (coordinator, U11 preparation, 2026-12-05): to QA the deterministic contact-sheet tool (`tools/contact_sheets.py`,
  output `01_extraction/REF-ARTWORKS/contact_sheets/sheet00..10.jpg`, 12 thumbnails/sheet), the coordinator viewed sheet00
  only (REF-ARTWORKS s000–s011: covers, title, contents page listing sections Novel Color Illustration / Monochrome
  Illustration / Color Illustration / Design Works / Special Talk, first three cover pages with illustrator comments at
  thumbnail size, unread). U11 falls after U10 in reading order; no content passed to participants beyond their unit.
- EXP-R11 (U11 reviewer, agent afc090733180809f8): while auditing page classification the reviewer read parts of the
  REF-ARTWORKS "Special Talk" (creator conversation) body on s124. Creator paratext at the reader's admitted horizon
  (same date as V08.5); quarantined in REVIEW.md, excluded from evidence by integration instruction. U11 principal and
  specialist report reading captions/comments only (principal: Special Talk body not read).
- Note (U11): the BW-ARTWORKS cover reuses an anime promotional illustration (identified by both U11 readers from art-book
  captions); anime material (REF-ARTWORKS s093–s099 per principal) identified and not analysed, per source boundary.

## 8. Participants (all agents; genuinely separate contexts)

All participants: Claude Code general-purpose subagents running `claude-opus-5-5` (Claude Opus 5.5), fresh contexts,
launched by the coordinator (same model, this session). Every participant received only `PARTICIPANT_BRIEF.md` plus an
explicit allowed-file list (see `tools/PROMPT_TEMPLATES.md`, `tools/SYNTHESIS_PROMPTS.md`). Principals were resumed
(same context) for integration after reading the specialist record and review. Specialists received only the neutral
fact sheet as entering state; principals and reviewers also received prior integrated records. Each participant's own
exposure statement and actual coverage (images viewed, parts read, compactions) is in section 0 of its record; the unit-level
coverage reconciliation is in each `UNIT_RECORD.md`; deviations are logged in §7 and summarised in `CHECKPOINT.md`.

| Unit | Role | Agent ID | Reasoning class | Specialist focus / note |
|---|---|---|---|---|
| U01 | principal (+integration) | a2e00f52256215f05 | SUBSTANTIVE_ANALYSIS |  |
| U01 | specialist | ad90ece598c8a63bc | SUBSTANTIVE_ANALYSIS | (A) language/pragmatics + (B) conduct/ordinary life (base responsibilities only) |
| U01 | critical reviewer | afbf960e4fda5f6a6 | SUBSTANTIVE_ANALYSIS |  |
| U02 | principal (+integration) | adcd94323c99b2bd0 | SUBSTANTIVE_ANALYSIS |  |
| U02 | specialist | ab2a6a1687262f794 | SUBSTANTIVE_ANALYSIS | directed relationships |
| U02 | critical reviewer | aff1ba5246131d354 | SUBSTANTIVE_ANALYSIS |  |
| U03 | principal (+integration) | aeeaa6bc644eebae6 | SUBSTANTIVE_ANALYSIS |  |
| U03 | specialist | a9137901b679a6059 | SUBSTANTIVE_ANALYSIS | thematic development, comedy, social context |
| U03 | critical reviewer | a4a49231e5e9dfe1b | SUBSTANTIVE_ANALYSIS |  |
| U04 | principal (+integration) | a5643f865493aad6e | SUBSTANTIVE_ANALYSIS |  |
| U04 | specialist | a72651f2643825fb1 | SUBSTANTIVE_ANALYSIS | character cognition and decision-making |
| U04 | critical reviewer | a8c08aa43c40d2661 | SUBSTANTIVE_ANALYSIS |  |
| U05 | principal (+integration) | a35c34fe9f18114c7 | SUBSTANTIVE_ANALYSIS |  |
| U05 | specialist | a3c8ebbc5124a15e0 | SUBSTANTIVE_ANALYSIS | illustration–prose relationship |
| U05 | critical reviewer | aaf1b702e704011e1 | SUBSTANTIVE_ANALYSIS |  |
| U06 | principal (+integration) | ae4294a5e1b2950dc | SUBSTANTIVE_ANALYSIS |  |
| U06 | specialist | ada5f24e3067f1cd7 | SUBSTANTIVE_ANALYSIS | literary form, focalization, narration |
| U06 | critical reviewer | aa2669676e3874f0d | SUBSTANTIVE_ANALYSIS |  |
| U07 | principal (+integration) | a32bbd60eaa002eaf | SUBSTANTIVE_ANALYSIS |  |
| U07 | specialist | a9bed5f1f8785d564 | SUBSTANTIVE_ANALYSIS | competing romantic and non-romantic interpretations |
| U07 | critical reviewer | a333b397b9556800e | SUBSTANTIVE_ANALYSIS |  |
| U08 | principal (+integration) | ad827623f1e03e874 | SUBSTANTIVE_ANALYSIS |  |
| U08 | specialist | aa9c4474f79266f57 | SUBSTANTIVE_ANALYSIS | BW-V01…06 vs SSS edition variants |
| U08 | critical reviewer | a36939b2ca8ae3830 | SUBSTANTIVE_ANALYSIS |  |
| U09 | principal (+integration) | a22a5c28ccbccfd5a | SUBSTANTIVE_ANALYSIS |  |
| U09 | specialist | a6855f7681a359f9f | SUBSTANTIVE_ANALYSIS | self-presentation vs conduct |
| U09 | critical reviewer | adc69d90e747e5a7d | SUBSTANTIVE_ANALYSIS |  |
| U10 | principal (+integration) | a0e4137681e791b39 | SUBSTANTIVE_ANALYSIS |  |
| U10 | specialist | a5855922880ad9163 | SUBSTANTIVE_ANALYSIS | character evidence qualification |
| U10 | critical reviewer | ada5b1aa534dad223 | SUBSTANTIVE_ANALYSIS |  |
| U11 | principal (+integration) | a7cf170388f16bcac | SUBSTANTIVE_ANALYSIS |  |
| U11 | specialist | a60680eebf42e1ab1 | SUBSTANTIVE_ANALYSIS | illustration and paratext evidence classification |
| U11 | critical reviewer | afc090733180809f8 | SUBSTANTIVE_ANALYSIS |  |
| U12 | principal (+integration) | a56a14bd0f213beec | SUBSTANTIVE_ANALYSIS |  |
| U12 | specialist | a68a374c14a071dfd | SUBSTANTIVE_ANALYSIS | directed romantic interpretations |
| U12 | critical reviewer | a6c3731dae6de0209 | SUBSTANTIVE_ANALYSIS |  |
| Synthesis C | synthesis author | a6bf1c701fb3e06b2 | DEEP_SYNTHESIS |  |
| Synthesis D | synthesis author | a9faa2462e9d62261 | DEEP_SYNTHESIS |  |
| Synthesis E | synthesis author | ada469f5754267fea | DEEP_SYNTHESIS |  |
| Synthesis review | independent critical reviewer of C/D/E (SYNTHESIS_REVIEW.md) | af3d978ef718f29cb | DEEP_SYNTHESIS | 54 claims (26 CONF, 26 REVISE, 2 REJECT); 54 anchors hand-checked + scripted locator sweep |
| Coordinator | PI / coordinator; deterministic work (extraction, hashing, concordance, contact sheets, freezes) | this session | ROUTINE_FAST / BOUNDED_STANDARD for deterministic work | verified one U03 dispute directly (V03:s013:p0306) |

## 9. Errata to frozen unit records and cumulative state (recorded, not edited)

Frozen files (`04_units/*/UNIT_FREEZE.sha256`, `05_cumulative/AFTER_U12.sha256`) were not altered after freeze. Errors found
later by the synthesis authors, the synthesis review (`06_synthesis/SYNTHESIS_REVIEW.md` §10) and the coordinator are recorded
here; the synthesis documents C/D/E already use the corrected forms.

| # | Location in frozen record | Error | Correction | Verified by |
|---|---|---|---|---|
| ER-01 | `04_units/U09_V08/UNIT_RECORD.md` CA-EV-U09-005 and §4 | Locator of 「…コーヒーそんなに得意…」 given as V08:s028:p0220 | **V08:s028:p0218** (p0219 Ti's reply; p0220 N's explanation) | E author; synthesis reviewer; coordinator (reading copy) |
| ER-02 | `04_units/U12_V09/UNIT_RECORD.md` §12 row 14 and §6 N→Y; repeated in `05_cumulative/ANALYTIC_STATE.md` §1.1 | 「八奈見用の角砂糖」 located at V09:s036:p0014 | **V09:s036:p0015** (p0014 is N's offer 「大丈夫？　角砂糖くらいしか…」) | E author; synthesis reviewer; coordinator (reading copy) |
| ER-03 | `04_units/U10_V08_5/UNIT_RECORD.md` (l.~409) | Km's line normalised as 「それはやめとく」 | Source: 「そ、それは、やめとく」 (V08_5:s018:p0132); stammer is characterization-relevant | D author; synthesis reviewer |
| ER-04 | `04_units/U10_V08_5/UNIT_RECORD.md` CL-006 | Quoted as 「一歩踏み出す」 | Source FI: 「一歩踏み出さないと」 (V08_5:s030:p0155) | D author; synthesis reviewer |
| ER-05 | U05 record (grove line) | A V05 line quoted joined across a witness print-line break (s002:p0733/p0735) | Treat as one sentence split by the V05 witness defect; cite both lines | Synthesis reviewer |
| ER-06 | `04_units/U10_V08_5/UNIT_RECORD.md` §3.3 / R-011; `05_cumulative/ANALYTIC_STATE.md` §1.3 | "No Yk or Km interior about N anywhere"; "Rico, Sk and Sa receive no FI at all"; ANALYTIC "held to corpus end" | **Scope note:** these absence claims are V08.5-scoped; read "held to corpus end" as "from U10 onward". V06:s023:p0561 gives Yk-focal interior whose object is unnamed (U06 D01). Absence claims inherit the scope of the unit that ran them | Synthesis reviewer (CA-SR-021/-040, O-06); D and E revised accordingly |
| — | E draft §1.5 row 3 (U05-03 「１個だけ！」) | — | **Not an error** (withdrawn by E author: the locator inherits s001) | E author; synthesis reviewer |
| ER-07 | `04_units/U06_V06/UNIT_RECORD.md` (Yk-focal V06:s023 passage) | V06:s023:p0578 「…なんでぬっくんなのか」 treated as interior | It is **speech** to Km (p0576 is Km's question); only p0561 (and p0580) are Yk free indirect interior | C author; D author; E author (all re-read p0559–0582) |
| ER-08 | `04_units/U10_V08_5/UNIT_RECORD.md` W20 (V08_5:s048) | Omission: Y interior data 「八奈見はなぜか安堵しつつ」 (p0075) and p0087 not registered among Y→N interior data | Omission, not error; registered in C (CA-SYN-012 rev.) | C author (revision log) |

## 10. Coverage summary and limitations (final)

- Admitted narrative fully read by unit principals: V01–V09, V08.5 (20 works), SSS (whole collection), BW-V01…BW-V09,
  BW-V08_5, BW-ARTWORKS. Each work was read independently by a principal and a specialist; reviewers sampled. REF-ARTWORKS
  (126 image pages) classified visually; no qualifying companion prose; creator "Special Talk" quarantined (EXP-R11).
- Illustrations: unit principals viewed every in-text image of their unit (per their §0 and the UNIT_RECORD coverage
  sections); specialists' image coverage was partial in several units (recorded per unit); reviewers viewed ≥6 per unit.
- Excluded and never opened: Official Anime Guide; anime; manga; unheld promos. Anime-derived art inside REF-ARTWORKS and the
  BW-ARTWORKS cover was identified and not analysed.
- Witness limits: V05 degraded conversion (§5); REF-ARTWORKS image-only.
- Independence limits: all participants are the same model family (Claude Opus 5.5) in separate fresh contexts, so
  independence is contextual, not model-level; the coordinator and participants have latent training-data familiarity
  with the series (recorded, not used as evidence). Several agents underwent context compaction (recorded per unit).
- Execution pause: weekly usage reached 99% at ~05:43Z on 2026-12-05; execution was checkpointed and resumed after the
  09:00Z reset per owner instruction (CHECKPOINT.md). No accepted state was lost.
