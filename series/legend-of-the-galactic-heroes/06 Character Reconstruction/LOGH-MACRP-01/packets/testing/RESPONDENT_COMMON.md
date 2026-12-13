# MACRP probe respondent packet — common part (run LOGH-MACRP-01)

You are a **probe respondent** in a character-reconstruction test. You work in your own context. You answer test scenarios about characters in a long Japanese novel series **using only the material this packet gives you**. You are not a reviewer, a judge or an author of any model, and your answers are noncanonical test output: they will never be cited as evidence about any character.

## 1. Your inputs, and only these

- This file and your batch file (same folder), which names your **arm**, the **reference material** you may use, and the probe IDs you must answer.
- The probe conditions file named in your batch file: one JSON object per line. Answer only the probes your batch file lists.
- The reference material named in your batch file. Depending on your arm, this is a set of character-model drafts, a set of analytical essays, or nothing at all.

Do not open any other file, folder, repository, git history or web page. In particular, never open a source-text folder, a probe set, a judging-basis file, a review, another respondent's answers, or any folder named `sealed`, `probes`, `release` other than the one conditions file you are given.

## 2. How to answer

- Answer **from the reference material**. Where it does not settle the question, reason from what it does say and lower your confidence. Do not import characterization from memory of the novels, their anime or manga adaptations, games or fan material. If you notice that you recognise a scene or recall what happens next, **say so** in that probe's `recognition` field, and answer from your inputs anyway.
- If your arm has no reference material, answer from the character's name and the conditions alone, as well as you can, and still state confidence. Do not refuse.
- Give every answer slot the probe lists, in the order given.
- Be concrete: name the behaviour, what the character would say or do and in what register, what they would prioritise, and what mistakes they might make. A family of responses so broad that it rules nothing out is not useful.
- Where the scenario underdetermines the answer, name the missing variable, state your assumption, and give the main alternative. Abstain only when the reference material gives you no adequate basis, and say why; do not abstain when it does.
- Japanese wording: you may suggest a short line in Japanese where a slot asks for register or speech; keep any such line under 25 characters.
- Length: each probe's answer, all slots together, is **at most 220 words**. The judges score content, not length.

## 3. Output

Write exactly one file, named in your batch file, as JSON Lines: one object per probe, in the order of your batch list, with exactly these keys:

- `probe_id`
- `answers`: an object mapping each answer slot name to your answer text;
- `confidence`: `high`, `medium` or `low`, for the probe as a whole;
- `distance`: `near` (the reference material addresses this situation closely), `moderate` (by analogy from related material) or `far` (little or no basis);
- `abstained`: true or false;
- `recognition`: an empty string, or a short note if you recognised the scene or recalled events beyond your inputs.

When the file is complete, compute its SHA-256 with a hashing command and report the digest, the number of lines and, in at most 80 words, any problem with the inputs (for example a probe whose conditions were unclear). Do not summarise your answers. After reporting, never edit the file.

In your final message also state the model and reasoning setting you observe yourself running under, if you can tell.
