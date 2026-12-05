---
series: MAEBASHI
artifact_type: japanese_voice_register_ledger
scope: V2 Japanese wording, translation, vocal performance, and audience-conditioned communication
generation: V2
status: canonical
source_boundary: "Initialized infrastructure for the intended Japanese television Episodes 01–12 reread; no V2 linguistic or vocal findings admitted."
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Maebashi Witches — Japanese language, voice, and register ledger

## Responsibility and initial state

This ledger joins source-language wording to performed communication while keeping the two evidence channels distinct. It preserves self-reference, forms of address, politeness, rhetoric, humor, silence, turn-taking, and changes with audience or pressure. It also records translation uncertainty and the limits of listening-derived transcriptions.

**Initialization: zero verified quotations, speaker attributions, voice observations, or register patterns.** No Japanese wording or vocal trait is imported from V1.

Apply the [method](../00%20Frameworks/MAEBASHI_ANALYTICAL_METHOD_V2.md), [continuous-AV companion](../00%20Frameworks/MAEBASHI_CONTINUOUS_AV_COMPANION_METHOD_V2.md), and [shared evidence envelope](MAEBASHI_PRIMARY_SOURCE_LOCATOR_AND_CLAIM_REVISION_LEDGER.md#identifiers-and-common-record-envelope). The [source manifest](../01%20Source%20Lock%20and%20Inventory/MAEBASHI_V2_SOURCE_MANIFEST.md) identifies the exact Japanese text/audio track and derivative lineage.

## Writing and evidentiary rules

The designated integrator alone updates accepted records. Independent AV workers use this schema in their own draft_noncurrent contributions and run-local deltas. The current ledger receives findings only after the whole-run freeze and accepted cross-run reconciliation; a disputed V1 quotation is never supplied to a blind worker as a transcription target.

Verify analytically load-bearing wording against source-attested Japanese text where available. If listening transcription is the only route, label its uncertainty and preserve competing hearings; do not represent an automated transcript or an uncertain hearing as authoritative text. Translation is an interpretation, not a substitute source. Retain only brief quotations needed to support the argument; extended scripts and lyrics remain outside analytical Git.

Speaker and singer attribution require adequate evidence. A familiar actor's voice, a close-up, a cutaway, subtitle timing, or a lyric pronoun does not independently settle identity. Record offscreen and ensemble uncertainty. Separate character, actor/performer, lyric speaker, addressee, and the person whose reaction is shown.

## Utterance and performance schema

Every entry carries the common evidence envelope.

| Field | Responsibility |
|---|---|
| voice_id | MAEBASHI-V2-VOI-E##_#### |
| speaker_id; attribution_basis; uncertainty | Identified or unresolved speaker and the source basis |
| addressee; audience; social_setting | Who is being addressed, who can hear, and relevant relationship conditions |
| source_text_locator; brief_japanese_anchor | Exact track/cue or legible text basis and only the wording needed for the claim |
| text_status | Source-verified, derivative-verified, listening-transcription-uncertain, or text-unavailable, with provenance |
| literal_gloss; contextual_translation | Recoverable lexical meaning and the interpretive rendering; explain consequential differences |
| self_reference; address_form; register | Evidence of pronoun/name choice, honorifics, politeness, dialect, syntax, or vocabulary |
| audible_observation | Concrete pitch contour, loudness, pace, breath, articulation, pause, overlap, laughter, crying, or other inspected feature |
| temporal_basis; measurement_status | Interval, contextual duration, and whether timing is measured, estimated, or unknown |
| communication_function | Request, refusal, repair, reassurance, concealment, joke, challenge, or another supported inference |
| inferred_emotion_or_motive | Interpretation separated from the audible feature |
| contrast_voice_ids; counterevidence | Comparable speech in another condition and evidence against a generalization |
| relationship_ids; behavior_ids; revision_ids | Related interactions, actions, and revision history |

Descriptions such as a softened ending or a longer pause require the actual audible comparison. A lexical switch can be established from text; its performed emotional force requires adequate audio. Soundtrack ducking, editing, microphone perspective, and genre convention can explain apparent vocal emphasis, so consider them before attributing intent.

## Register and communication patterns

A pattern record uses MAEBASHI-V2-SPCH-#### and names the subject, audience/pressure conditions, supporting utterance IDs, exceptions, evidence horizon, confidence, and extrapolation limit. Distinguish an established habitual choice from an isolated occurrence. Do not reduce a person's voice to a pronoun or a string of catchphrases.

An eventual character monograph should explain how the person communicates in ordinary prose, using these records for verification. A voice model, if later separately undertaken, must distinguish natural communication from theatrical, sung, quoted, rehearsed, or deliberately imitated speech.

## Accepted utterance and performance register

No entries are accepted.

| Voice ID | Speaker / addressee and context | Japanese text basis | Audible observation / interpretation | Horizon / revision |
|---|---|---|---|---|

## Accepted communication patterns

No register or voice patterns are established.

| Pattern ID | Subject and conditional pattern | Supporting utterances | Exceptions / uncertainty | Acceptance / revision |
|---|---|---|---|---|
