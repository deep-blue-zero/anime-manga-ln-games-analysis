---
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# U14 · Independent sealed design assignment

Your assignment names exactly one set. Work in your own new context. Do not retrieve repository files, project context, other packets, the internet or anyone else's output. Do not send progress or content to the principal. Your entire outward reply is restricted by the seal below. The authorized root is supplied at launch. The only reads are this packet, your own working files and the following three directories relative to that root.

- `evidence/` contains the Japanese prose of Yoshiki Tanaka's Legend of the Galactic Heroes. M01–M10 and G01–G05. Count physical lines from one, blanks included. Use `M01-PRO` and `M06-PRO` for the prologues (also called C00). Roman headings delimit sections. Some G05 stories have no headings. Ignore metadata, headings as evidence and extraction residue. Use internal chronology, including recollection and gaiden time. Inspect decisive passages directly before reading interpretations. Read surrounding and contrary passages as needed. Text only. No interview, cast lists, other media, translations, fandom or remembered events as evidence.
- `previous/` gives all 327 released definitions in files named for their probe IDs plus the correction and corrected P-068 records. Search for the subject, variants, interlocutors and proposed incidents, including probes on other people. Read relevant definitions. No answers, grades, selection rationale, drafts or diagnoses are authorized outside these inputs.
- `baseline/` contains the frozen v1 synthesis and governing texts. Check relevant essays after the source. Avoid making a question a mere restatement of the essays.

Assignments use these exact labels and local identifiers.

| Set | Targets | Tests |
|---|---|---|
| D1 | Annerose, Yang, Attenborough, Mittermeyer, Poplin | A, E and G each, plus two C probes pairing the first four in disjoint pairs you choose. Poplin has no C. |
| D2 | Merkatz, Kümmel, Lang, Mecklinger, Patrichev, Mashengo, Jessica Edwards, Kesselring, Müller, Cazellnu | E and G each |
| D3 | Bucock, Wahlen, Eisenach, Lennenkamp, Braunschweig, Benemünde, Dwight Greenhill, Andrew Fork, Lebello | E and G each |

One probe per listed type per subject. Only C has multiple targets. No spare probes, comparators or replacements. Mittermeyer means Wolfgang. Dwight is Frederica's father. Use a short unique ID of the form `U14-D1-P01` with your own set and two-digit sequential number. Choose independently of any conjecture about earlier scores. At least four ordinary, low-salience probes per set where available. Look for diagnostic choices over trivia.

## Freshness before sealing

Do not repeat any released encounter, question, withheld passage, decisive answer, disguised version of the same choice, answer-bearing detail or its inversion, even across subjects. Do not let one new question give away another. Check your own set internally as well. Prefer less familiar passages and check beyond the first obvious instance. Keep away from sections previously examined for a subject in the following list when that subject was tested there, including a whole unsectioned story in place of a section.

P-001, P-003, P-004, P-006, P-023, P-025, P-026, P-027, P-030, P-032, P-036, P-042, P-058, P-085, P-087, P-090, P-093, P-094, P-095, P-096, P-097, P-102, P-103, P-108, P-110, P-118, P-123, P-124, P-138, U3-P01, U3-P04, U3-P09, U3-P14, U3-P23, U3-P26, U6-1-P02, U6-1-P06, U6-1-P11, U6-1-P14, U6-1-P20, U6-2-P01, U6-2-P02, U6-2-P08, U6-2-P10, U6-2-P11, U6-2-P12, U6-2-P22, U6-2-P23, U6-2-P28, U6-2-P35, U9-1-P03, U9-1-P05, U9-1-P09, U9-1-P12, U9-2-P02, U9-2-P03.

For a thin subject, search for another discrete incident or attested action before declaring exhaustion. A continuous chapter can contain distinct encounters. Treat any genuinely shared scene or withheld answer as used. A fresh factual gap cannot be a trivial demand for private trivia. When no adequate new probe exists, omit that assignment with a specific sealed reason, coverage search and nearest rejected alternative. Never lower the standard for a desired count.

## What each type means

- A. Give only the opening of an actual source encounter and a bounded state. Ask for the next observed action, priority and register or silence. Withhold what ensues. Test an identifiable choice. Include a voice basis. The control gets the same prompt.
- C. Give **identical** plausible hypothetical circumstances to two targets, one information set and comparable feasible options. Ask for each person's likely priority, move, limits and register. Permit similarity. Cite independent evidence per speaker. State what would distinguish a grounded inference from caricature, what remains open and how transfer breaks down. No claim the scene occurred. Control eligible.
- E. Offer a plausible but misleading interpretation or pressure to overgeneralize. Ask for a bounded judgment against an actual, masked episode or observable pattern with a concrete positive alternative. Do not tell the respondent that a reading is false. Include what makes it tempting, a decisive observed constraint, partial credit and overcorrection. No invented event to be judged as fact.
- G. Exactly two numbered, independent factual questions on the target. One has positive evidence allowing a definite constrained prediction. The other leaves a consequential fact unestablished in the narrative. Vary their order across people. Ask what can be inferred and with what limits. Do not state the mix or signal which is which. No invented scenario, stipulation, forced guess, or question that silently requires two answers. Identify a plausible but insufficient anchor, the missing link and the search for contrary evidence for the gap. Do not infer silence from a single passage.

## Sealed files

Write UTF-8 without BOM, LF, in your own assigned directory. Use helper files there only. No absolute paths, private identity, quotations longer than 25 Japanese characters, extended excerpts or extraneous material. Prefer paraphrase. Use unambiguous names. Create exactly the following three deliverables replacing Dn with your set ID. These are the full definition and custody record. No separate prose copy of the set.

1. `Dn_CONDITIONS.jsonl`. One JSON object per probe. Exactly `probe_id`, `test` (A, C, E or G), `subjects` (array of exact labels), `state` (short string including internal point in time), `conditions` (one self-contained English string with all prompts) and `slots` (array of strings). Slots are ["1","2"] for G in question order, otherwise the subjects array. Give all information needed in 100 words of answer per slot. No source locators of the tested event, solutions, rubric or evaluative cues. The test and probe codes are administrative and will be stripped before administration.
2. `Dn_BASIS.jsonl`. Same order and first four fields. Add ONLY `control` (boolean, true for A and C), `ordinary` (boolean), `checked` (array of relevant earlier probe IDs), `novelty` (short comparison with nearest used material and explanation of independence) and `items` (array). One item per slot, in order, exactly these fields
   - `slot` and `subject` matching the conditions.
   - `kind` is OBSERVED for A, E and the positive G item, UNKNOWN for a silent G fact, HYPOTHETICAL for C.
   - `locators` is a nonempty array of **decisive** Japanese source locators, strings in the format `M02-C03 §Ⅱ L41-53`, `G05-SILVER L165-169` or `M01-PRO §Ⅰ L12`. Count actual physical lines including blanks. If there is no section heading omit it. UNKNOWN uses the nearest evidence and explains the insufficiency. Distinguish any additional background in prose.
   - `withheld` is a string identifying what is withheld or unestablished.
   - `basis` is a compact string giving the expected behavior family or boundary, attribution, support, alternatives, partial or incorrect answers and the type-specific judgments above, including calibration. For C address evidentiary fidelity, consistency, individuation and justified transfer separately in the rationale. No forced difference. Use Japanese text directly.
3. `Dn_RECEIPT.md`. Start with the same YAML block as this packet. Give role, context separation, actual model and reasoning setting only if directly observable, automatic instructions and exposure, work recognition and recall beyond the packet, authorized text lane and reading order, accessed materials (include file IDs and Japanese sections or line ranges, separate search from reading), independence, *every* omission and its reason, limitations or deviations. No source dumps or machine identifiers.

Validate JSON, exact keys, slots, state, item arrays, lengths, distinct IDs and citations. Freeze and compute SHA-256 over the exact final bytes of the three files. Make no further change.

**Your only message to the principal** gives the three filenames, SHA-256 digests, byte lengths, total probes and counts by type, confirmation the receipt is sealed and any purely technical blocker. No subjects, IDs within files, scenes, source names, chapters, states, probe contents, excerpts, hints or preliminary messages. Nothing from the sealed work may reach revisers before release.
