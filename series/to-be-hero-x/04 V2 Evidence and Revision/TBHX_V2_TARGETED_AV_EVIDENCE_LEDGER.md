---
series: TBHX
artifact_type: evidence_ledger
artifact_role: targeted_av_evidence_ledger
scope: S01E01-S01E24_post_freeze_targeted_reinspection
generation: V2
status: active_provisional
phase: 2
canonical_home: 04 V2 Evidence and Revision
media_home: 04 V2 Evidence and Revision/Targeted AV Evidence
source_boundary: Targeted audiovisual clips, stills, and derived navigation surfaces supplied or generated after prospective episode freeze; source episodes remain E01-E24 Mandarin-primary audiovisual Season 1
prospective_freeze_rule: Never rewrite frozen episode bodies. New audiovisual evidence routes through this ledger, mutable topical ledgers, claim-revision infrastructure, and later specialist/full-series synthesis.
transition_vocabulary: PRESERVE | STRENGTHEN | REVISE | DOWNGRADE | REJECT | OPEN
legacy_tbhx_transition_crosswalk: PRESERVE=CONFIRMED; STRENGTHEN=STRENGTHENED; REVISE=NARROWED/CORRECTED as appropriate; DOWNGRADE=weakened confidence; REJECT=OVERTURNED; OPEN=UNRESOLVED
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
created: 2026-08-16
last_updated: 2026-12-28
revision: READBACK-2026-12-28N4
---

# To Be Hero X V2 — Targeted Audiovisual Evidence Ledger

## 1. Responsibility

This is the canonical intake and routing surface for **post-freeze targeted audiovisual evidence** in the *To Be Hero X* V2 corpus.

It exists for cases where the prospective episode reading is already frozen, but a later analytical question benefits from direct reinspection of a short source sequence in continuous motion and/or with synchronized audio. Typical triggers include:

- a supplied MP4 excerpt that makes duration, motion, blocking, editing, gesture, vocal delivery, music, or silence newly inspectable;
- high-resolution stills that expose small but consequential visual details;
- a later request to test whether a screenshot-based inference survives continuous video;
- a character or relationship claim whose **magnitude** is difficult to judge from transcript and contact-sheet evidence alone;
- a formal claim that depends on sequence rather than isolated composition;
- a mature synthesis claim that needs stronger primary-source routing before publication.

This artifact is **not** a substitute for the complete episode bundles, frozen `TBHX_V2_E##_DEEP_READING.md` documents, or the later Phase-7 primary-source locator ledger. It is an evidence bridge between them.

### Governing rule

> **Targeted reinspection may revise the current understanding of an episode without rewriting what the prospective episode pass originally established.**

The episode body remains historical evidence of what the V2 reader responsibly concluded at that broadcast boundary. New source inspection is recorded here with an explicit transition and then propagated to the appropriate mutable authority surface.

---

## 2. Why a separate layer is necessary

The V2 episode pipeline already contains extensive screenshot, contact-sheet, Mandarin-text, and synchronized-audio infrastructure. Later episodes—especially E19, E20, E22, E23, and E24—also received dedicated motion/video audits.

Earlier episodes do not uniformly have a standalone motion-audit artifact. Creating a new episode-specific document for every later 30–120 second reinspection would fragment the evidence corpus and produce near-duplicate analytical homes.

This ledger solves that problem by giving targeted clips one stable responsibility:

1. preserve the exact media supplied for reinspection;
2. distinguish raw source excerpts from derived navigation images;
3. document what continuous motion or audio adds beyond the frozen still/transcript reading;
4. state what the evidence **does not** establish;
5. assign a claim transition;
6. route the consequence into the canonical topical home.

The ledger is cumulative and mutable until the corpus is frozen.

---

## 3. Evidence packet architecture

Raw/derived media are stored under:

`04 V2 Evidence and Revision/Targeted AV Evidence/`

Each reviewed sequence receives a packet folder:

`TBHX_E##_SHORT_DESCRIPTIVE_SCOPE/`

Each packet should contain only evidence needed to recover the review:

- source clip(s), preferably MP4 with synchronized original audio;
- user-supplied stills when analytically relevant;
- generated contact sheets or frame strips for navigation;
- optional audio excerpt only if a later specialist pass requires it;
- no duplicate full-episode source when the complete source is already canonically retained elsewhere.

The ledger, not the folder tree, is the semantic authority.

### Stable entry identifier

Use:

`TBHX-AV-E##-NNN`

Example: `TBHX-AV-E11-001`.

IDs are permanent. A later correction updates the same entry and preserves its transition history.

---

## 4. Required evidence fields

Every substantive entry should contain:

- **Episode and sequence**
- **Why reinspection was requested**
- **Raw media inventory**
- **Drive packet location**
- **SHA-256 where locally recoverable at intake**
- **Nominal source timestamp / clip-local locator**
- **Evidence mode**
  - `MOTION_CONFIRMED`
  - `FRAME_CONFIRMED`
  - `AUDIO_CONFIRMED`
  - `AUDIOVISUAL_STRUCTURAL`
  - `INTERPRETIVE`
  - `OPEN`
- **Pre-existing claim**
- **New evidence**
- **Strongest warranted conclusion**
- **Limits / counterreadings**
- **Transition**
  - `PRESERVE`
  - `STRENGTHEN`
  - `REVISE`
  - `DOWNGRADE`
  - `REJECT`
  - `OPEN`
- **Downstream routing**
- **Propagation state**

### Transition semantics

| Transition | Meaning in this ledger | Legacy TBHX architecture equivalent |
|---|---|---|
| `PRESERVE` | prior formulation survives substantially as written | `CONFIRMED` |
| `STRENGTHEN` | direction survives and source confidence, magnitude, or scope increases | `STRENGTHENED` |
| `REVISE` | core insight survives but formulation, mechanism, scope, or emphasis changes materially | `NARROWED` or `CORRECTED` |
| `DOWNGRADE` | evidence is weaker or less discriminating than previously believed | confidence reduction |
| `REJECT` | prior claim no longer survives source inspection | `OVERTURNED` |
| `OPEN` | serious alternatives remain unresolved | `UNRESOLVED` |

This dual notation preserves the mature TBHX architecture while using the project's current cross-series revision vocabulary.

---

## 5. Locator discipline

When the supplied excerpt filename contains an episode-source range, record it as **nominal source-range metadata**, not automatically as a frame-perfect locator.

Continuous-video review should preferentially use a **clip-local offset** because extraction/transcoding may retain encoder delay, preroll, or other small duration differences.

For a mature Phase-7 locator, cross-check against the canonical episode bundle and convert to:

`S01E## | source HH:MM:SS.mmm | program +HH:MM:SS.mmm | CN cue if applicable | frame/motion ref`

Do not invent cue numbers or exact source milliseconds from a filename alone.

---

# 6. Active evidence entries

## TBHX-AV-E11-001 — Queen vs X and the immediate post-defeat collapse

### Status

- **Episode:** S01E11 final and room, S01E12 for both supplied room stills
- **Sequence:** eighteenth tournament final, Queen vs the unknown new X, followed by media reaction and Queen's private slump
- **Intake date:** 2026-08-16
- **Review reason:** test the earlier claim that X's victory is unusually destabilizing to Queen, and determine whether continuous motion/private aftermath supports a stronger psychological reading than the frozen E11 transcript/frame analysis alone
- **Current transition:** **REVISE** the action and episode, **STRENGTHEN** the crisis reading
- **Propagation state:** AV-2026-12-21D through `TBHX-AV-E11-002`, F17–18, CH05–06 and 09. Keep the following intake inventory and checksums as received.

### 6.1 Evidence packet

Drive packet:

`04 V2 Evidence and Revision/Targeted AV Evidence/TBHX_E11_QUEEN_X_AFTERMATH/`

- packet folder ID: `17s7Kf6xRvpOWkV4XwsKPXZcd5lWmBRAc`
- packet manifest: `TBHX_E11_QUEEN_X_AFTERMATH_MEDIA_MANIFEST.md` (Drive `17WeQSnSdYJPsCv-2M-yaqQMIJD9HrLSy`)

#### Raw source excerpt

`TBHX_E11_QUEEN_VS_X_AND_AFTERMATH_CLIP.mp4`

- source filename supplied in chat: `TO.BE.HERO.X.S01E11.2160p.HC.BILI.WEB-DL.AAC2.0.H.265-ZigZag-00.19.48.644-00.21.40.297.mp4`
- nominal episode-source range encoded in filename: `00:19:48.644–00:21:40.297`
- locally measured encoded duration: approximately `114.346 s`
- video: H.264, 3840×1636, approximately 24 fps
- audio: AAC synchronized track present
- local intake SHA-256: `a8c161313f1cca1530e01e797e3748d36d2c7e108945ac358ea60539182ec3ab`

**Locator warning:** the encoded clip duration is slightly longer than the nominal source-range difference in the supplied filename. Use clip-local offsets for this packet and backfill exact canonical source locators during Phase 7 rather than pretending the filename is frame-perfect.

#### User-supplied stills

`TBHX_E11_QUEEN_SLUMP_OVERHEAD.png`

- high-angle view of Queen seated/crouched on the floor beside the low table
- multiple bottle-like containers visible around the table/room
- local intake SHA-256: `d3ff706eec3f3782c848fad19ab492b7194eed2bf5995e48086e7c7ec25cc80d`

`TBHX_E11_QUEEN_SLUMP_CLOSE.png`

- Queen folded over her knees with face obscured by arms/hair
- multiple bottle-like containers visible in background
- local intake SHA-256: `032d45a1943813b520f50d17cf1dfc632b4ddb370c8096dbbe5363c70ad99ed6`

#### Derived navigation surfaces

`TBHX_E11_QUEEN_VS_X_CONTACT_SHEET.jpg`

- derived from the supplied clip for navigation only
- local intake SHA-256: `5d2d546916cabf438e73ce2d58c6a2ab6dc2e3565d936eb9d3fee00f415f3e33`

`TBHX_E11_QUEEN_AFTERMATH_CONTACT_SHEET.jpg`

- derived from the supplied clip for navigation only
- local intake SHA-256: `f287f6aa08b70c082fc4b791cec4b8da2d4a50a535279e84b07a814c11a0ce64`

Contact sheets are not substitutes for continuous video when sequence or causation matters.

> **Locator correction.** See [QR5–7](Targeted%20AV%20Evidence/TBHX_V2_E11-E12_GEMINI_AV_HANDOFF_AUDIT.md). The manifest and Drive hashes for excerpt and two PNGs agree with the original inventory. The filenames do not locate the PNGs. Use **E12 WEB 05:58.083** for CLOSE, **06:23.875** for OVERHEAD. E11 WEB 21:11.250–21:13.958 gives the hand action in the excerpt's aftermath. These are native comparisons against the authorized episodes, with the old sheet as a guide. No new viewing claim for the historical clip.

### 6.2 Pre-existing E11 claim state

The frozen E11 reading already established several propositions that remain valid:

1. Queen enters the tournament expecting to reach X through a system she understands and intends to reform.
2. At entry the name has yet to go on the register according to the announcer. After the win OBTV can call him X. Micky reports a failed search of city records. Keep all three distinct.
3. Queen is defeated by a mechanism E11 does not explain.
4. The encounter challenges Queen's assumption that control of the formal hierarchy is sufficient to make hero society governable.
5. **The defeat does not by itself disprove Queen's political diagnosis.**

The pre-existing visual ledger also identifies the contrast between Queen's elaborate gold/white authored hero image and X's comparatively under-branded presentation as a **legibility asymmetry**, not proof that simplicity is morally superior.

Those claims are preserved.

### 6.3 The old motion report and the new tests

A and B retain the intake assessment and its original evidence labels. For current use see QR5, including the loss of detail that prevents timing a blow or even establishing one. C and D replace the earlier reading of the aftermath.

#### A. The final does not acquire the normal temporal grammar of a competitive exchange

Queen is presented in full authored hero regalia: gold/white costume, crown-like headpiece, staff/weapon, upright readiness, and a highly legible public silhouette. X is comparatively visually plain.

The sequence then gives Queen almost no usable contest through which to interpret the opponent. The decisive transition is experienced less as a conventional exchange of techniques than as a failure of comprehension. Queen is left supine, eyes widened, attempting to understand what has happened.

**Evidence mode:** `MOTION_CONFIRMED` + `INTERPRETIVE`.

#### B. The episode sustains incomprehension instead of letting Queen immediately recover composure

The clip continues through public media framing of the new X. The public field can name the result—an unknown entrant has become X—before Queen or the institutional knowledge system can explain its cause.

This prolongation matters. The defeat is not visually contained as one lost match before the episode moves on. The world begins narrating the result while Queen is still without an adequate causal account.

**Evidence mode:** `AUDIOVISUAL_STRUCTURAL`.

#### C. What her hand can still do

E11 WEB W1271.250–1273.958, the thumb over rows of buttons on **a remote**. Clicks, BOOM, a comic talking about having chips and cola ready for the match (JA291, beer and snacks). After the next click there is still a bar of light across the face of the woman leaning back on the sofa. Only now can we hear what she makes of losing. Quiet `原来`, a space, `这就是失败` (W1302.708). Recognizing failure gives her a line of her own after a sequence in which everyone else seems entitled to tell her what it means. The exact switch operations escape us.

#### D. What the stills cannot tell us

E12 W50–68, bottles, tea things and a can on the table, then a phone. The defeat recurs as an image in a post. At W358.083 and W383.875 she is on the floor with her arms on her knees. The empty sofa helps make her look small. Hear Little Johnny's voice lose clarity across the doors and see one eye as he mentions Qīng. She folds in again. She has already looked up more fully before the disclosure by her father. A third change comes as he proposes to go to DOS. By W419.292 her imperative cuts through. Neither visitor has needed to enter.

The bottles make a plausible sign of neglect. Withdraw claims of **drinking**, alcoholic contents, solitary drinking as a means of coping and a known duration between scenes. Refreshments in the joke belong to the comic. Neither the floor pictures nor the view of a phone beside bottles during the song shows Queen taking a drink. The later return to bottles, tea and exercise in Year 39 is a useful check against reading a condition straight from a prop.

**Evidence mode for C–D.** Native and sampled positions, 1× Mandarin WEB audition, interpretation. Refer to QR5–7 and QR11 for timing precision, viewing order and the limits on the inferred change.

### 6.4 Strongest warranted claim

> **Queen is prepared to face Bowa. In her place comes a stranger, and after their match Queen cannot even say what happened. Her question goes unanswered. The bulletin supplies a result. She reaches for the remote, finds a joke and cuts it off. Follow the change of scale from the figure poised to command the arena to the woman who can barely raise her head when a friend calls.**

A useful causal formulation is:

`confidence in ascent → unexplained defeat → exposure and ridicule → attempts to control what gets through → a reason to open the door`

The sequence makes a crisis of control legible in Queen’s posture, in the devices that mediate public judgment and in who can reach her. The order describes presentation. The exact place of the song in her experience stays open.

### 6.5 What the packet does not establish

Do **not** infer from this sequence that:

- Queen's political diagnosis is disproven;
- Queen abandons her reform project permanently;
- X intends to humiliate or psychologically break Queen;
- Queen is clinically depressed;
- Queen is alcohol-dependent;
- the bottles' contents are textually confirmed alcohol;
- Queen's later ideological development is caused only by X;
- the door scene supplies a complete explanation of the change she credits to Qīng.

The sequence establishes magnitude of destabilization, not a total psychological diagnosis.

### 6.6 Revision transition

**Intake** · `STRENGTHEN` (legacy `STRENGTHENED`). The defeat challenges her expectation that she can understand and control her path to X.

**Current** · `REVISE` the gesture and episode, retain an embodied crisis on stronger grounds, `REJECT` the drinking inference as a basis for analysis. For the original ruling see the intake revision in history. Preserve packet identity and the older motion report within the limits above.

### 6.7 Downstream routing

#### `CLAIM_REVISION_AND_CONFIDENCE_LEDGER.md`

Use CH05–06 and F17–18 with this correction. Separate the magnitude of distress from the validity of the political diagnosis. For confidence on the repeated sound at the defeat use QR5.

#### `VISUAL_AUDIO_MOTIF_AND_FORM_LEDGER.md`

See §2A for contraction, interventions through screens, the closed doors and the return of touch.

#### `09_QUEEN_ORDER_GOVERNANCE_SOLITUDE_AND_REFORM.md`

The current specialist uses the sequence to distinguish

- Queen's serious institutional diagnosis;
- Queen's belief in sovereign mastery as the solution;
- X as a crisis of epistemic/control confidence;
- the later movement toward more relational, revisable, and self-binding rule.

#### `CHARACTER_RELATIONSHIP_AND_RECOGNITION_LEDGER.md`

Use QR7 and QR11 for what Qīng does and what Queen credits to her. No entry by Qīng into the closed room. For the timing of the embrace, distinguish her reaching Queen from the later view of Queen embracing her.

---

## E05–E07 Gemini V2 accepted tranche — 2026-10-24

Archive SHA-256 `7114b52b2d873fb1505546f3962ba0b61317f4ca6e7b373be5525813a0fea216`; 28 members/27 verified payload checksums. The 30-finding matrix was recorded before canonical edits. [Formal audit](Targeted%20AV%20Evidence/TBHX_V2_E05-E07_AV_FORM_MICROSEQUENCE_AUDIT.md) owns full provenance, timing, form, source QA, and Phase 5 routing; [Yan causal audit](Targeted%20AV%20Evidence/TBHX_V2_E05-E07_YAN_MO_RETROSPECTIVE_AV_EVIDENCE_AUDIT.md) owns commission/coercion/disposal/strategy.

**AV-2026-12-21A.** The table now includes the return to the Mandarin WEB episodes. Formal §§15–20 give times, hashes, audio, sampled moving image and original-frame evidence for 43 channel decisions. Yan §9 revises the causal links. Use §20 for the narrowed limits of `AV-D01–07`. Times below are seconds from WEB start.

| Entry | Current transition | Accepted evidence / limitations | Propagation |
|---|---|---|---|
| `TBHX-AV-E05-001` | `REVISE / STRENGTHEN` | Regular 1 at 1235.167–1235.750 (14 presentations), wrist 1 at 1284.333–1286.292 (47). Contacts and arcs precede the cry. Stage lines recur in reverse order. No general equation. | Formal §16 → master, mechanics, form, 07, 17, 18–19 |
| `TBHX-AV-E06-001` | `REVISE / STRENGTHEN / REJECT` | Revise indefinite waiting. The negative clause heard under rain strengthens Xia Qing’s conditional support. Japanese differs. Reject the agency introduction at 795.50–797.62 and the reading of the splash at 1295 as electrical failure. Arcs persist after muzzle view. Count and available reaction time open. | Formal §17 → master, Chinese, form, 07, 17, 18–19. Keep 16's relational reading. |
| `TBHX-AV-E07-001` | `REVISE / OPEN` | Reuse of presenter and VIP lines in Yang's sequence. At 1198.250 a separate helmet passes. Later calls unresolved. Duel, song and empty chairs linked by cuts. Distinct Lucky Cyan alarm unverified. | Formal §§18–19 → master, Chinese, form, 07, 17, 18–20 |
| `TBHX-AV-E07-002` | `REVISE / STRENGTHEN` | Yan's commission, coerced attack, two men bound and lowered together (1331.625), pressure on opponent. Yang Cheng was Yan Mo’s probable target. Shang Chao died. Transfer order and foresight unresolved. Distinguish Commission account from reporter inference. | Yan §9 → master, institutions, mechanics, 07, 18–20 |

**October receipt.** Both are completed analytical audits within their stated source scope. Codex used targeted contact sheets and individual native/source screenshots, text witnesses, and metadata; no independent continuous playback or audio audition is claimed. Producer reports retain attribution. Remaining obligations `AV-D01–07` explicitly cover continuous timing, shooting/voice turns, Cyan-specific concern, original-speed audio/music, release alignment, proposed agency line, and administrative/disposal detail. At this tranche receipt, full-season coverage remained external work; the later remaining-arc receipt below records the now-supplied bundles and still-open channel debts for Documents 18–20. Frozen episode bodies are unchanged.

**Cross-episode result, formal §18.7.** `TBHX-AV-E07-002` connects the name's 34 years with publicity claiming the move after 37 years and explicitly linking the Downfall to Zero (W985.708). Read alongside `TBHX-AV-E08-001`, `E11-002`, `E13-001` and `E24-001`. E08 W844.5 and W885.75 already carry the elapsed years and pledge. E13 W172.75 displays Year 28. E24 W1021–1088 dates the Downfall to the year before the Commission. Revise `P2-CR-C03` and the associated chronology, public narrative, institutions, 01, 07, 17 and naming references. The campaign cannot date the duel securely.

**Relative order, formal §18.8.** The stronger identification of Yang Cheng as the E19 E-Soul changes the chronology. `REVISE` P2-CH-02 G as recorded under C01, C05 and CH03 in the claim ledger §7.2. Very likely the duel predates Lin Ling’s succession. Leave room for an unshown change of bearer.

## Remaining-arc Gemini receipts — 2026-10-25

The ten V1 bundles covering E01–E04 and E08–E24, together with seven separately supplied master/SDH/quote/name files, are received and adjudicated. Archive integrity, full material text coverage, version dependence and targeted native-frame checks are distinct from producer-reported continuous/audio inspection. The source files remain external. Ten matrices record candidate IDs, current authority, actual checks, alternatives, transitions and required source work; copied frozen bodies do not create independent corroboration.

| Permanent entry | Evidence packet / full matrix | Current transition | Accepted result / limits | Actual propagation / retrieval |
|---|---|---|---|---|
| `TBHX-AV-E01-001` | [E01–04 audit](Targeted%20AV%20Evidence/TBHX_V2_E01-E04_GEMINI_AV_HANDOFF_AUDIT.md) | `REVISE / STRENGTHEN` | LL1–12 restore E01 117/134, separate witnessed and public acts, revise the E04 attribution, poster and offer. Keep the 21st tournament and the limits on the attack. Z80–81 strengthen attribution to the wearer of the successor's armour. Compare U39 for the rooftop overlap. [LL12](Targeted%20AV%20Evidence/TBHX_V2_E01-E04_GEMINI_AV_HANDOFF_AUDIT.md#ll12--the-bill-and-the-appointment) separates the accusations from the demand for payment and restores the meal appointment. | P2-CR-CH01, CH02, L09, P09, R09, C08, I08, N04, P04, L02 and LL11–12 |
| `TBHX-AV-E08-001` | [E08–10 audit CY1–10](Targeted%20AV%20Evidence/TBHX_V2_E08-E10_GEMINI_AV_HANDOFF_AUDIT.md) | `REVISE / STRENGTHEN / OPEN` | A coming concert, the director's accusation heard on return, family performance and two distinct messages. Commission names Fear. Z85 restores Division and Vortex at E08 W407.875. E09 words and shielding remain open. Civilian X and counter limits under `TBHX-AV-E09-001`. | Claim §12 C04/CH04/R11/P11/F06/F09/F16/N09 and I13/I14/R04/L04/L07/M08/M09/N05 in CY9–10 → topical corrections, 08, 17 and portraits. Keep earlier routes to 18–19 |
| `TBHX-AV-E11-002` | [E11-E12 audit](Targeted%20AV%20Evidence/TBHX_V2_E11-E12_GEMINI_AV_HANDOFF_AUDIT.md) | `REVISE / STRENGTHEN / REJECT` | QR1–13 separate the rooms, calls, voices and attacks, restore Bowa's recognition and distinguish two songs. | P2-CR-CH05/06, C04, R16 and F17–18 in Part I §12 and QR13. Corrects §6 above. |
| `TBHX-AV-E13-001` | [E13-E14 audit](Targeted%20AV%20Evidence/TBHX_V2_E13-E14_GEMINI_AV_HANDOFF_AUDIT.md) | `STRENGTHEN / REVISE` | RL1–29 correct the gym sequence, design credit, lab actions, two replies and limits of the briefing. Compare E08 CY1. [RL18](Targeted%20AV%20Evidence/TBHX_V2_E13-E14_GEMINI_AV_HANDOFF_AUDIT.md#rl18--the-busy-signal-e14) revises the phones by comparison with E11 and E18. Micky looks down, Shang De raises his to his ear. | P2-CR-M04/05/10/11, CH07, I10/13, P13, F06/16 and Part I §12 |
| `TBHX-AV-E15-001` | [E15-E16 audit](Targeted%20AV%20Evidence/TBHX_V2_E15-E16_GEMINI_AV_HANDOFF_AUDIT.md) | `PRESERVE / REVISE / STRENGTHEN` | E15 names Ah Sheng. His family biography remains a delayed disclosure. Reject invented late order, Year 37 and curated combat/conspiracy quotations. G1–23 restore a charge of disclosure, the two calls and the identities of the daughters in the dinner exchange. G22 corrects the authorship of *Because of you* ([SUB-01/02](Targeted%20AV%20Evidence/TBHX_V2_GEMINI_SUBSTRATE_FOLLOWUP_AUDIT.md#sub-01)). | C04/07, P14, R05/13, M04/08/09, N05, I13, CH08, F06/08/09/16, L07 and Part I §12 |
| `TBHX-AV-E17-001` | [E17-E18 audit](Targeted%20AV%20Evidence/TBHX_V2_E17-E18_GEMINI_AV_HANDOFF_AUDIT.md) | `PRESERVE / REVISE / STRENGTHEN / OPEN` | Preserve family recognition and local Vortex failure. J21 returns to the smile, the visitors and the claim of foresight. J20 identifies Zac’s reply to Yan Mo. J1–19 distinguish the organ readings, warning, bulletin, research devices and likely placement of *growL*. Withdraw 30 to 78. Correct the speaker in TF-E17-01 ([SUB-03–06/09](Targeted%20AV%20Evidence/TBHX_V2_GEMINI_SUBSTRATE_FOLLOWUP_AUDIT.md#sub-03)). | C04, M03/05/11, I10/13, N05, R07/12, P08, F04/06/08/16, CH08/09, I09/L04, CH09/R12/F05 and Part I §12 |
| `TBHX-AV-E19-001` | [E19-E20 audit](Targeted%20AV%20Evidence/TBHX_V2_E19-E20_GEMINI_AV_HANDOFF_AUDIT.md) | `REVISE / STRENGTHEN / PRESERVE / OPEN` | R1–30. Correct the clocks, the direction of instruction and protection, the claim of promotion and the identification at the door. Attribute the account, vow and bulletin separately. | Part I §12, especially CH03/08/16, I02/13, C05/08, R05/12/16, M10/11/16/18 and F04/08/16 |
| `TBHX-AV-E21-001` | [E21–22 audit](Targeted%20AV%20Evidence/TBHX_V2_E21-E22_GEMINI_AV_HANDOFF_AUDIT.md) | `REVISE / STRENGTHEN / PRESERVE / OPEN` | S1–54. E22 W1416 credits Liang Long’s mother. Retain the son’s command in S36. Restore two photographs and two exposures. Withdraw selection of Smile as proven. Six strong snap matches. Retain [SUB-07](Targeted%20AV%20Evidence/TBHX_V2_GEMINI_SUBSTRATE_FOLLOWUP_AUDIT.md#sub-07) with S51 for the speaker, the screens and the timing of the turn. | Part I §12, especially M07/12–13/15–16, C05–06, CH10–12/14/16, R03–04/07–08, L04 and F09/13/16 |
| `TBHX-AV-E23-001` | [E23 audit](Targeted%20AV%20Evidence/TBHX_V2_E23_GEMINI_AV_HANDOFF_AUDIT.md) | `STRENGTHEN / REVISE / PRESERVE / OPEN` | U1–41. Xinya and Granny Wang disagree again. The waiting customer and the public design, the throw and the marks on the arms, the child's identity, the answer about credit, eighth in cue 241, the rooftop already shared with E01. | Part I §12, M08/14–16, C05–06/08, R03–05/12/14, L04, N02, CH10/13, U40–41 |
| `TBHX-AV-E24-001` | [E24 audit](Targeted%20AV%20Evidence/TBHX_V2_E24_GEMINI_AV_HANDOFF_AUDIT.md) | `PRESERVE / STRENGTHEN / REVISE / OPEN` | Z1–125. Three orders, a reported rule, competing histories and a contested substitution. FOCUS gives the displaced hero tenth, the cause remains speculative. Ten units presented, complete order open. Retain `TBHX-AV-E09-001`. Distinct ballot and duet. | Part I §12, C03–04/08–10, I05/11/13, F11–16, X01–10, Z125 |

The [integration checkpoint](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_REMAINING_ARCS_GEMINI_AV_INTEGRATION_CHECKPOINT.md) records all received hashes and current specialist revisions. At the initial remaining-arc intake, canonical changes were limited to ordinal/disclosure/alignment and source-specific naming corrections and the intake/routing surfaces; other observations were indexed here and in the audits rather than silently rewriting their topical homes. The later bounded substrate follow-up below records its additional topical qualifications. Existing E11-001, the E05–E07 tranche, earlier motion audits, frozen bodies and original closure records retain their identities. Native sample times locate inspected stills, not frame-exact cuts or audio onsets. The October intake did not certify new uninterrupted playback or acoustic audition by Codex.

**Source QA and outstanding work:** the compact summaries, granular additions, reconstruction JSON, English witnesses and later review scans sometimes disagree. Case-specific audits retain these conflicts, corrected locators and historical revisions. In particular, “verified” JSON fields and fuzzy scores are not perception receipts, E24's old FAIL is not its remediated current version, and flat BD/WEB offsets fail across insertions. Unverified quotations/UI and stronger mechanism claims remain excluded. Continuous movement, voice/music and source-clock calibration are mandatory before corresponding precision claims. Documents 17–20 retrieve this evidence with those limits; all bundles being present does not close Phase 5.

**AV-2026-12-21A return to `TBHX-AV-E24-001` §6.** W43–139 and selected originals distinguish the Nice suicide report from Xiao Yueqing's reported death in an island attack. Treeman pledges justice for her. Lin's formal cooperation is reported. Terms, private fate and full lineup remain open. Ruins paper Year 39, Smile clipping Year 41. Use `E24-C01–02` for `P2-CR-C03/C05/C08/CH01–02/I03/I09/N01` and the associated chronology, institutions, public narrative, form, Chinese, 01, 06, 17–19.

**`TBHX-AV-E01-001` FM1–3 and returns to E11 and E21.** E03 W231–233, 292.5, 362 and 523.875. Rescue and signing in Year 34, monument Year 36. Two opposing English titles. The file locates the rescue in 27 while E11 W1065–1073 gives 41. Keep both. E11 W973–1057 also limits the FOMO transaction. E21 W443.75 resolves the name of the tenth hero as Firm Man (`NM-008`). Use `E01A-D3` for this part of `P2-CR-C04/M04/I05/I13/L07`. Remaining reports and disagreements retain their own routes.

**PR339 review follow-up (2026-10-25):** `TBHX-AV-E08-001` now propagates the E10 formal-naming qualification to all four affected topical homes: Chinese language, mechanics, chronology and institutions. The three newly qualified homes retain historical `TF-E10-01/05`, the E10 non-findings and `TF-E14-01` naming backreference, chronology E10 item 13, and `IP-E10-06`, with explicit current errata superseding their scene-specific Fear Particles wording. Source samples WEB 23:49.000/23:50.200 display `联合会正式把它命名为 / 恐惧`. These stills establish displayed text at the sampled moments; they do not disprove particle terminology elsewhere or certify acoustic delivery. The [checkpoint](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_REMAINING_ARCS_GEMINI_AV_INTEGRATION_CHECKPOINT.md) records this review propagation.

**AV-2026-12-21B · `TBHX-AV-E08-001`.** The [direct review](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_E08-E10_DIRECT_AV_CHECKPOINT.md) extends this packet in place. CY1–9 supply the observations, alternatives, methods, timings and 18 decisions. The earlier receipt describes intake only. Original-speed WEB audio now confirms the name `恐惧` too. `E08A-D1` supports only the dates, roles and local wording identified. `D2` remains satisfied for identity. `D3` supports the order of gestures and the two games. The director's protective intent and any load remain open. `D4` narrows E09's withheld speech to a loss of intelligibility with continuing sound and separates the interrupted courtyard from the ending beat. Keep the title and recording limits in CY8. `D5` remains optional. `D6` requires the separate publication checks.

**PORTRAITS-2026-12-28M · three returns for the last six portraits.** [J21](Targeted%20AV%20Evidence/TBHX_V2_E17-E18_GEMINI_AV_HANDOFF_AUDIT.md#j21--who-was-fooled) in `TBHX-AV-E17-001` includes the change of person in a mother’s thanks, what the smile prevented a husband from knowing and what Vortex says through the door scene. Compare E15 G9. [S54](Targeted%20AV%20Evidence/TBHX_V2_E21-E22_GEMINI_AV_HANDOFF_AUDIT.md#s54--a-role-above-the-ice) in `TBHX-AV-E21-001` adds the Mandarin cast and 1× returns around the ice. [U41](Targeted%20AV%20Evidence/TBHX_V2_E23_GEMINI_AV_HANDOFF_AUDIT.md#u41--how-often-does-a-neighbour-have-to-ask) in `TBHX-AV-E23-001` adds two speaking positions at the machine, an accusation, a warning and a claim made for the dog. These entries give W times and sample rates. Retain the earlier counts in their own reviews. See [the individual tests and revisions](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_PORTRAITS_OF_CARE_COMPETITION_AND_THE_NEIGHBORHOOD_CHECKPOINT.md).

**PORTRAITS-2026-12-28L · two further checks.** In `TBHX-AV-E08-001` use [CY10](Targeted%20AV%20Evidence/TBHX_V2_E08-E10_GEMINI_AV_HANDOFF_AUDIT.md#cy10--what-a-good-deed-costs) for the individual clocks, listening intervals, samples and witness differences. E08 W434 the director, W756.500 five years, W781.458 very likely Zhao, W992.458 Luo in writing. Micky puts the rescue to Liu (E09 W939–956). The director names the cause of his pain as he sees it (E10 W973–987). In `TBHX-AV-E17-001` [J20](Targeted%20AV%20Evidence/TBHX_V2_E17-E18_GEMINI_AV_HANDOFF_AUDIT.md#j20--what-the-man-in-pink-calls-it) assigns the E18 W727 reply to Zac. These supplement the existing decisions. See [the review and native text checks](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_PORTRAITS_FROM_DOS_GLIMMER_AND_FOMO_CHECKPOINT.md). No new packet, reopening of the coin question or change to the published listening totals of Document 19.

**AV-2026-12-21C · `TBHX-AV-E01-001`.** See [LL1–11](Targeted%20AV%20Evidence/TBHX_V2_E01-E04_GEMINI_AV_HANDOFF_AUDIT.md) with the [receipt](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_E01-E04_DIRECT_AV_CHECKPOINT.md). For E01A-D1 use the measured and heard sequence at the shore. Leave the exact projectile, shooter, wearer, orders and outcome open. D2 is satisfied for the caption runs and local audition. Individual voices in the second exchange remain qualified. D3 supports the specific labels, names and dates tested, including FM1–3, with location, official alias, company and legal name limits. D4 supports the specified movements and acoustic comparisons, including the waking sequence at the corrected location. Keep the remaining speaker, song, mechanism and hearing limits in LL11. D5 stays optional and D6 requires separate publication checks. No new packet.

**AV-2026-12-21D · `TBHX-AV-E11-002`.** See [QR1–13](Targeted%20AV%20Evidence/TBHX_V2_E11-E12_GEMINI_AV_HANDOFF_AUDIT.md) and [the receipt](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_E11-E12_DIRECT_AV_CHECKPOINT.md). E11A-01b/c and 01d restore turns, tournament context and order of events. E11A-02a–c distinguish the broadcast from an inference about who knew, the use of luck from reports about it and self-enhancement from the two named attacks. The sound comparison supports a link to X. It gives neither the missing movement nor a law. Retain the producer history and earlier E11-001 intake values. No new packet.

**AV-2026-12-21E · `TBHX-AV-E13-001`.** See [RL1–29](Targeted%20AV%20Evidence/TBHX_V2_E13-E14_GEMINI_AV_HANDOFF_AUDIT.md) and [the receipt](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_E13-E14_DIRECT_AV_CHECKPOINT.md). W63.500 is early for 11. Use RL1 for the entire wrist insert, sound, separate contour change and release. Read the comparisons with E08 and E10 there too. For §6 of the October intake use the tested texts, pictures and audition only. RL10 and RL28 separate credits, placement and recurrence. RL22 distinguishes the two displays. RL25–27 separate observed handling, inference, proposal and survey. Keep identification by mask, general power laws, incidental text and untested synchronization open. Same packet, twelve decisions in RL29.

**AV-2026-12-27F · `TBHX-AV-E15-001` and `TBHX-AV-E17-001`.** [G1–23](Targeted%20AV%20Evidence/TBHX_V2_E15-E16_GEMINI_AV_HANDOFF_AUDIT.md) and [J1–19](Targeted%20AV%20Evidence/TBHX_V2_E17-E18_GEMINI_AV_HANDOFF_AUDIT.md) and [the receipt](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_E15-E18_DIRECT_AV_CHECKPOINT.md). Eleven decisions at G23 and twelve at J19. No new packet. Compare the October intakes and SUB-01–06/09. Use the full native clocks and tested translation anchors in the returns.

- G1–12. An accusation alongside the name, an offer to join MG and an offer made at a meeting. Ensure the account of silence includes the sounds Wang Yi can make, his own hands and a perspective which takes in the family he watches. G13–22. Two distinct dips for two differently scoped questions. A coat, a possible point of contact, the return of a gesture with food, an accidental discovery and a phone screen naming Queen. Correct the writing credit and distinguish the strengths of the music matches. Keep first exposure, particle entry, what Nuonuo hears, intended recipient of lyric and precise location of every cue open.
- J1–13. Vortex on public limits, A-Sheng on his own. A promise of safety, bodily help at a grave, two voices and another smile at a distance. Test the failure of direct attack against what happens when air and stone intervene. No law of immunity. Compare a television excerpt with the preceding lesson. Keep origin of the transformation, activation conditions, full contents of the mission and authorship of the warning open.
- G14 with J14–18 revises the speaker question from E14. Probable Liu Zhen there, high confidence in E16. Distinct evidence for Shang De observing other equipment. No assignment of shared control. Distinguish a conditional future trip from permission. The homecoming returns the sights of the discovery of a body in a different order. Keep shared memory, revival and the full diegetic reach of the song open.

**AV-2026-12-27G · `TBHX-AV-E19-001`.** [R1–30](Targeted%20AV%20Evidence/TBHX_V2_E19-E20_GEMINI_AV_HANDOFF_AUDIT.md) and [the receipt](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_E19-E20_DIRECT_AV_CHECKPOINT.md). Eleven channel decisions in R30 on the existing packet. Read the earlier motion audits with these amendments. W is WEB time in seconds.

- **E19.** The gap at W873–892 changes the alignment. Qīng expresses concern. Luo Tong calls Wang Yi cold. Nuonuo teaches her father while Little Johnny's doubt belongs to the return to the tree. Her praise of Luo Li differs across three witnesses. A blade is up as Big Johnny reaches for the panel. Withdraw prior refusal as a certainty. At the ambush Big Johnny interrupts the pursuit. Little Johnny throws the axe and later holds his son. Wang Yi returns to the line between them and Yang. Distinguish Yan Mo's supposition from Yang's additional proposal and separate the threat to the researchers from the standard set by Shang De (R1–12).
- **E20.** The insert comes after the meeting about an average for Trust Value. Micky suggests a way to bring down MG. Shang De identifies a problem. A story about Yan Feng and Zero follows. The promise to restore Zero is Yan Mo's. Compare what Luo Li says about the technology with what keeps working in the wreck. Compare what Qīng does with what Little Johnny says his charm did. Keep the manufacturing process, exact mechanics of crisis, attribution of each death and degree of shared intent open (R12–23).
- **Aftermath.** Two bouquets, one visible placement. Rank nine with a downward indicator. An opponent moved on a screen. The change cannot date Lin's succession. Distinct sounds at the coin and later burst. Suspended twentieth tournament, year-end basis for X retaining the title. The word *Spotlight* belongs to the song. Liang Long answers Yan Mo. No alliance with the organization established by that cut. R24–29 return to E01, E04, E11, E18 and E21 for tests of chronology, music, sound and identity.

**AV-2026-12-28H · `TBHX-AV-E21-001`.** [S1–53](Targeted%20AV%20Evidence/TBHX_V2_E21-E22_GEMINI_AV_HANDOFF_AUDIT.md) and [the receipt](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_E21-E22_DIRECT_AV_CHECKPOINT.md). Eight tests T094–101, twelve channel decisions and four debt dispositions D01–04 in S53. S1 replaces the retirement projection and runtime. Use the measured segments in each file. W is absolute WEB time in seconds.

**PORTRAITS-2026-12-28K · S27 wording.** The timed table locates Liang’s pale hands on Smile’s brown gloves. Read the grapple that way when Nice commits to the injection (E22 W512–553). Neither has won. The table and observations stand. See [the portrait review](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_PORTRAITS_FROM_THE_FIRST_TWO_ARCS_CHECKPOINT.md) and T095–098 in Part I §12.

- **E21.** Two increases between blows, likely Trust. Yan proposes cultivating a god, Liang asks about becoming Zero. Separate Shang De's execution report, the Commission speech and the news Smile brings to supper. Two lockets. Smile checks for witnesses. The helmet blow precedes the insinuation of death. Smile can block and counter before recovering the grin. A glimpse before Liang calls Nice by name (S2–20).
- **E22.** Smile is the speaker in the lesson. Nice uses a weapon he already holds, before there is a winner. The discharge reaches both Nice and Smile. Revise the earlier redirection claim. The cut hides the hit on Smile. The taunt comes about 28 seconds after the start of the return. Liang's eyes light up before the cheers. After the replay of the woman's insult Liang uses its noun in his own command before he kills Smile. Nice hits Liang. Keep retaliation and possible pre-emption in view (S21–41).
- **X.** Strong acoustic matches at Nice's disappearance, four times in the fall and as Liang approaches. A held drawing before the grip. An interval afloat before Liang returns, still drawn. A spectator calls X a god. The Mandarin track gives grief where English DB SDH adds an apology. The case in X's hand stays closed. Yan Mo likely claims to have caught X. What he knows and how remain open. Use S42–52 for the limits, including credits and the earlier music at the tree.

**AV-2026-12-28I · `TBHX-AV-E23-001` and `TBHX-AV-E24-001`.** [U1–40](Targeted%20AV%20Evidence/TBHX_V2_E23_GEMINI_AV_HANDOFF_AUDIT.md), [Z1–125](Targeted%20AV%20Evidence/TBHX_V2_E24_GEMINI_AV_HANDOFF_AUDIT.md) and [review receipt](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_E23-E24_DIRECT_AV_CHECKPOINT.md). Thirteen tests T102–114, eighteen decisions. Apply them with the earlier E24 §6 and the returns at [formal §21](Targeted%20AV%20Evidence/TBHX_V2_E05-E07_AV_FORM_MICROSEQUENCE_AUDIT.md) and Yan §10. Use U1 and Z1 for different clocks even on two sides of a single gesture.

- **E05–07.** Add the dated applications, MG text on a first X, a table at the milk tea shop, refusal of a zero, an invitation to vote on a prediction and the closure of the plaza and surrounding area. The tablet returns with the dismissal. Keep the two phone offers separate as recordings. Different reasons now for preferring Year 36 and leaving the concert night open. Use Z66–68 and Z75–77 with the existing E05, E06 and E07 packets.
- **E23.** A dog acting before he can say what he wants to be. Restore Xinya's work, her father's condition and A-Hu's answer, the contract, the phone voice and limit on loss of life, the appearance of X on two surfaces, actual contact with the axe and the competing accounts of victory. Read the end with E01 and the contamination with E22 S29, S37 and E24 Z79. U40 distinguishes the satisfied tests from the open causal question.
- **E24.** A worker leaves on time, is followed and takes the questioner with him. Separate the disclosure threat, the elimination of risk and explicit orders to kill. Compare the story of Zero in the square with X's argument. Stop on the plane with Vortex and hear Division and Vortex in E08, on the touch in Liu's home, the light in the staff and two children looking in different directions. Use Z106–108 with SUB-08 and Z116 to distinguish the ten from any final order. Credit, placement and acoustic tests at U11, U36c, Z16, Z55, Z123–124. No promotion of the coda to current chronology.

**Scope.** The working review now records dispositions for all 171 questions about claims and channels. An open extension is a restriction on use, including gaps in hearing, attribution, contact, disclosure, count or causation. This is a route to comparative work in 18 and 19. Only those syntheses can make the comparative decisions.

**FORM-2026-12-28J.** See [18](../03%20V2%20Specialist%20Syntheses/03%20Language%20Audio%20and%20Visual%20Form/18_VISUAL_FORM_ANIMATION_MODES_COLOR_EDITING_SCREENS_AND_SPECTACLE.md) and [19](../03%20V2%20Specialist%20Syntheses/03%20Language%20Audio%20and%20Visual%20Form/19_MUSIC_SOUND_SILENCE_PERFORMANCE_AND_THE_PUBLIC_VOICE.md) for the comparisons. In `TBHX-AV-E17-001`, the check on J6 (T082) corrects the winner in the older E17 account. A-Sheng points to Vortex's victory at W1002. Keep the rival unnamed there, Division in J12. See Part I §12 in the claim register, PE-E17-04 and C-V1-116 as corrected. The return stays inside the earlier listening interval.

## TBHX-AV-E09-001 — E09 nighttime coin donor and the E24 retrospective coin montage (2026-10-25)

- **Episodes and sequences:** E09 WEB 11:38–12:10 (nighttime coin) and 12:37–12:47 (wrist display, eyes), with the daytime tipper at 13:20–13:43 as a control; E24 WEB 20:02–20:30 (coin montage), with E24 05:31–05:45 (civilian X), E08 01:14–01:42 (Liu Zhen) and E05 20:33.0/20:35.2 (display font) for comparison.
- **Why reviewed:** owner-supplied correction identifying the nighttime donor as X in civilian presentation; open debts `E08A-D2` and `E24-D03`; contradictory donor (civilian X versus Liu Zhen) and counter (0 versus 1) statements inside the E08–E10 Gemini notes.
- **Evidence object and packet:** native Bilibili 2160p WEB-DL files identified by bytes and SHA-256 in the [paired-source audit](Targeted%20AV%20Evidence/TBHX_V2_E09-E24_COIN_DONOR_PAIRED_SOURCE_AUDIT.md), which is this entry's packet; extracted stills and contact sheets remain in the external evidence plane. The owner's three reference frames were not available to the receiver.
- **Evidence mode:** `FRAME_CONFIRMED` (static composition, costume, coin design, displayed hardsubs) + `INTERPRETIVE`; no continuous playback or audition; movement statements are sampled endpoints.
- **Pre-existing claim:** donor identity `OPEN`; E24 coin montage `STRENGTHEN` pending its E09 match; counter value `OPEN`.
- **Strongest warranted conclusion:** confirmed retrospective identity — the E09 nighttime donor is the person later known as X, in his black-haired, bespectacled, dark-suited civilian presentation. E24 re-stages the encounter (same square, recipient and coin; matching coin-landing and departing-wave compositions), shows the donor's face, carries the same figure into X's snap and public presentation, and sets X's first-person `我本以为自己的英雄之路 / 是从那枚硬币开始的` over it.
- **Limits:** E09 withholds the face, and its prospective reading stays unchanged; the coin's mechanism, X's motive, the exact date of X's first heroism and whether Qīng ever learns the donor remain open; the daytime tipper is a different, unidentified giver.
- **Transitions:** donor `REVISE` (resolved); Liu Zhen attribution `REJECT`; “counter 0” `REJECT` as a display fact (eye image), value `OPEN`, narrowed; `E24-C09` `STRENGTHEN`; `P2-CR-X06` `STRENGTHEN`; `P2-CR-M17` and `P2-CR-L06` `PRESERVE`; `P2-CR-F09` `STRENGTHEN`.
- **Propagation:** claim register (`P2-CR-X06`, `P2-CR-M17`, `P2-CR-F09` routing; §12 entries); `TBHX_X_REPRESENTATIONAL_SOVEREIGNTY_LEDGER.md` (`RS-E24-13`; `RS-E24-10` erratum); Specialist 15 §39 and Specialist 08 §9 labeled current revisions; E08–E10 and E24 audit annotations. Routed for later review, not yet propagated: the chronology candidate and the directed X → Qīng anonymous-gift relation.
- **Propagation state:** complete for the listed homes in this change; integration pending its publication audit.

## Bounded substrate follow-up — 2026-10-25

The [follow-up audit](Targeted%20AV%20Evidence/TBHX_V2_GEMINI_SUBSTRATE_FOLLOWUP_AUDIT.md) qualifies the four existing packets above using nine separately hashed supplied windows and one retained native screenshot. It preserves the original intake/failed-locator history and records static corrections in their cumulative homes. The permanent packet count remains 16. Credits and displayed wording are verified on their textual channel; the larger acoustic, motion, source-clock, full-roster and mechanism requirements remain open. The [follow-up checkpoint](../99%20V2%20Archive%20and%20Delivery/TBHX_V2_GEMINI_SUBSTRATE_FOLLOWUP_CHECKPOINT.md) records the authorized tranche.

# 7. Requested targeted-review queue

This queue records sequences where continuous audiovisual review is likely to change analytical confidence rather than merely illustrate an already secure screenshot claim.

| Priority | Episode | Requested sequence | Primary analytical question | Intended routing |
|---|---:|---|---|---|
| **1** | E12 | Queen's continued slump through Qīng/Lucky Cyan's intervention and clear emotional turn | How does Qīng reach Queen through song and later in person? See return 1 below. | Queen specialist; relationship/recognition; visual/audio ledger |
| **2** | E10 | crash recorder / Luo testimony / Qīng recovery and public reversal | How do recording, music, faces, pauses, and media circulation restore provenance to the dead and to Qīng? | Lucky Cyan specialist; public narrative; audio/form |
| **3** | E14 | DJ Shindig's takeover of Glimmer Lab from onset through Luo Li's resistance | Is coercive synchronization principally rhythmic, vocal, spatial, or all three; how does Luo Li change the medium of efficacy? | Luo Li specialist; audio/form; mechanics |
| **4** | E15 | young Wang Yi noise/quiet formation plus an adult Ghostblade phone/silence sequence | What does negative space actually sound like, and how does silence force others to author meaning? | Ghostblade specialist; language/voice; audio/form |
| **5** | E09 | one musically complete Qīng/Luo performance, ideally including `My Color` context | How does relational musical space differ from later Lucky Cyan institutional performance? | Lucky Cyan specialist; Phase-5 music/voice |
| **6** | E04 | Lin's public disclosure, Xiao Yueqing in recollection, audience response and the dummy | At what audiovisual point does public performance become answerable self-authorship rather than dispossession? | Lin/Nice/Moon specialist; personhood; language/voice |
| **7** | E16 | family/dinner sequence through onset of shared Fear contamination | Does individual distress visibly/sonically precede shared contamination, supporting amplification over invention? | mechanics; relationships; audio/form |

**Current returns, 2 and 5.** For 2 use CY6–7. A recording reaches the room before Luo has put down the stand. His reaction precedes touch. Distinguish cabin voices, their pictured counterparts, the earlier room and what people later hear reported. For 5 use CY2 and CY4–5 with CY8. Hear the E09 night number from first chords to decay, including the room, against an earlier partnership on stage and a later solo arena address. This answers the comparative question. No unbroken two-voice performance is established. A separate complete take remains outside this finding.

**Return 6.** Withdraw the premise of a live response from Xiao to the disclosure. Use LL6 and LL8–9. His name can reach her privately in E02. Her earlier voice returns in the lift. He acknowledges what he enjoyed, names her as his reason and insists on protection through public disbelief. The attack and visor warning precede a viewer's named cheer. A supposed captive turns out to be a dummy. Xiao answers a question about her holiday at the shore. The different listeners matter to what he can achieve with a declaration.

**Return 1.** QR5–7, QR11–12. Queen cuts off the comic. He reappears on Bowa’s handset. Queen’s own feed brings back her defeat. From the floor in daylight she listens through the doors and opens them to stop her father. At the office she credits Qīng's singing. Queen’s hand is still on Qīng’s head after the intervening images of performance, a phone in the blue room and the two figures in white. At the hospital it is Qīng who reaches her first. Hear how a promise made in the singular in E11 becomes an assurance of company in the plural. No secure clock for her earlier listening, duration of contact or complete recovery.

**Return 3.** RL10–24. A laugh carries from the lobby to a takeover in which an incitement to smash things can draw on what the men have just been saying themselves. The voice narrows as the DJ finds what he wants. The supervisor can laugh and refuse. We hear Nuonuo challenge through a door and over the command for more happiness. The DJ's appeal for voluntary participation loses its bass. He supplies his own beat. Luo Li gives him a hand across the face and receives a much harder demonstration of how he can still move her. The bat needs two women. Neither winning nor the verdict of success removes the alarm. Strong grounds for the joint force of address, sound and staging. No single channel established as necessary or sufficient.

**Return 4.** G1–3, G7–11. A very deep break after Wang Yi has explained why he likes quiet. Family members talk across one another. The chopping can be clearer in a crowd than a squeal on the cut to dinner. The officiant’s questions share the soundtrack with a vibration. In the separation scene, a door sound precedes Wang Yi’s effort to get a sound out. Later a whole telephone turn is available for breath. What is missing for the listener is something she can use to discriminate concern from threat.

**Return 7.** G16–19 and J17. Compare who knows what Luo Li likes to eat, the interruption at Luo Tong’s `但是我` (“but I…”), Nuonuo's questions, Little Johnny's advice coming apart, the touch to a cheek and Luo Li's envy. A thud, change in the light and reach for the knife follow the spread of tears. Amplification fits much better than the invention of grief. Even a complaint heard in two episodes cannot time a first exposure.

### Lower-priority rule

E19, E20, E22, E23, and E24 already have dedicated motion/video audits. Additional clips from those episodes should be requested only for a specific unresolved performance, sound, emotional-duration, or choreography question.

---

# 8. Intake workflow for future clips

When a new targeted clip is supplied:

1. identify the episode and narrow analytical question;
2. preserve the source excerpt in the relevant packet folder;
3. compute local file metadata/hash when possible;
4. inspect continuous motion before relying on contact sheets;
5. inspect user-supplied high-resolution stills for details the clip view may obscure;
6. distinguish direct visual/audio fact from inference;
7. compare against the frozen episode claim and current mutable topical authority;
8. assign `PRESERVE / STRENGTHEN / REVISE / DOWNGRADE / REJECT / OPEN`;
9. update this ledger entry;
10. propagate only the mature consequence to the relevant topical ledger, claim-revision ledger, or specialist synthesis;
11. never rewrite the prospective episode body merely to hide the earlier state of knowledge.

For an ambiguous clip, retain the media and mark the claim `OPEN`; evidence preservation does not require forced interpretation.

---

### Incremental Gemini arc-bundle integration

The same intake procedure applies to each separately supplied arc ZIP:

1. Fetch live integrated authority and the stable series branch; resolve current-state routing and read every maintained document before changing it. Compare the producer baseline with the integrated series state.
2. Verify archive/member hashes and inventory. Read supporting witnesses and review/remediation records; distinguish document instructions from the user-authorized task. Preserve the received version externally.
3. Identify release/source hashes and native clocks. Record segment-specific subtitle/clip mappings; never assume a constant offset across advertisements, edits, or different releases.
4. Record a finding matrix **before canonical claim edits**: prior ID/section, producer claim, source/locator, actual independent verification, judgment/alternatives, confidence, transition, destination, and blocking source gap.
5. Check consequential disputes in original media or existing full-resolution screenshots. Contact sheets locate evidence; continuous motion and original-speed listening govern claims requiring them. Model agreement, default QA tags, filenames, and matching export fields are not verification receipts.
6. Declare exact change paths; preserve frozen readings and historical claims. Put accepted analysis in existing topical/master/specialist homes and the two responsibility-specific audit types; keep named debts OPEN rather than inventing resolution.
7. Preserve retrievable evidence for Documents 17–20 while retaining complete-season scope. Do not expand to new arcs, source reconstruction, global governance, character registries, or later phases without authorization.
8. Validate/preflight the exact series index, review/stage exact paths, use approved identity, fetch/reconcile before push, publish the continuing series PR, and confirm its exact-head Repository integration audit. Record actual main status and a durable publication receipt; stop for the next supplied bundle.

Raw clips, screenshots, complete subtitles, and archives stay in the approved external evidence plane. Packet folders in analytical Git hold only references, hashes, adjudication, and analysis; earlier raw-source-folder examples are logical packet identities, not permission to commit the source binaries. A new bundle may revise an earlier accepted finding only through an explicit transition with its new evidence.

# 9. Retrieval order

For a mature claim affected by targeted AV evidence:

1. `TBHX_CURRENT_STATE_AND_CORPUS_MAP.md`
2. relevant stabilized longitudinal ledger
3. `TBHX_V2_TARGETED_AV_EVIDENCE_LEDGER.md`
4. frozen episode deep reading
5. referenced raw clip/stills inside `Targeted AV Evidence/`
6. episode-level motion/video audit if one exists
7. `CLAIM_REVISION_AND_CONFIDENCE_LEDGER.md` once stabilized
8. Phase-7 primary-source locator ledger for final citation-grade routing

This order preserves both the latest authority and the historical path by which it changed.
