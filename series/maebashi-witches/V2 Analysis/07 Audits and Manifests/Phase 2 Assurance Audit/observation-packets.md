---
title: "Neutral observation packets"
series: MAEBASHI
artifact_id: MAEBASHI_V2_PHASE2_OBSERVATION_PACKETS
artifact_type: analytical_assurance_audit_supplement
generation: V2
run_id: MAEBASHI-V2-PHASE2-ASSURANCE-20261205
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
source_boundary: "Admitted Japanese WebRip TV E01–E12 and the pinned V1/V2 analytical corpus"
analytical_baseline: 5354ece8ec2a8867d1d997ee372157c6ee70eb9f
---

# Neutral observation packets

The observer receives one packet and the named media only. Each clock is the original WebRip TV episode timeline. Do not supply the coordinator’s decision key, the task’s previous responses, Japanese subtitle text, filenames describing an expected answer, or repository analysis for the first pass. Freeze the returned wording and uncertainty before exposing any comparison. The verification register gives each packet’s current status.

## VQ-01 · E12

Source `MAEBASHI-E12-RAW-WEBRIP`, Japanese audio stream 0:a:0. Use 20:22–20:32 as context. The closer window is 20:24.0–20:30.2. Listen once at normal speed. Give the sung phrase in kana, mark the audible syllables between the repeated expression and the following particle, and identify boundaries masked by accompaniment. Use a pitch-preserving slower presentation only as a declared second pass. Report both if they differ. The task requires a listener who can discriminate Japanese consonants and vowel duration within polyphonic singing. A waveform or spectrogram may aid timing but does not supply a word. An estimate within 0.1 s is adequate for locating the phrase.

## VQ-02 · E02

Source `MAEBASHI-E02-RAW-WEBRIP`, 23:11.0–23:20.5. Inspect the Japanese stereo track and original video at 24000/1001 frames per second, with the ability to step individual frames. Identify the sequence of movements and changes of speaker. For each speaking interval, record whether a mouth is sufficiently visible, the speaker’s identifiable features, and the limits imposed by angle and cuts. For an off-camera voice, use identity-blind, on-camera reference utterances from the admitted episodes, including an unused positive control. An answer of “unresolved” is admissible. Do not supply a character-to-appearance map. Mark visual onsets with source PTS and give a separate uncertainty for each attribution.
