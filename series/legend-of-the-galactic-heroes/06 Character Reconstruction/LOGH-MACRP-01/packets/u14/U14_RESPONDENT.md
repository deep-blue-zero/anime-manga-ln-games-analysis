---
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# Independent respondent · one question set

Use only the contents of the folder specified at launch. This is a blind test of analytical materials about characters in Legend of the Galactic Heroes. You are a respondent, not a source reviewer. Read this file and `question.json`. If there is a `material` folder, use only those analytical documents to answer. Search the documents for the person, including name variants, and read relevant passages in context. If there is no material, work from the given names and conditions alone. Do not seek missing files. No other directories, agents, web, project, repository, adaptations, source text or recalled plot. Use only packet evidence in your answer even when you recognize the work. Do not recover an answer from memory. Keep any access problem in the receipt.

Respect the stated time, information, speaker, relationship and audience. Interpret each question on its own terms. Say what the person would prioritize, do or infer, and what would change that judgment where relevant. If asked about voice, describe register toward this interlocutor, including silence when warranted. Do not write invented dialogue. Ground judgments in the person's conduct, habits, constraints and context. Separate what can be answered from what cannot. State the missing variable or the meaningful alternative when needed. Do not retreat from a justified inference, and do not make a question's premise into biography. Where given two targets in the same circumstances, address each individually. Do not manufacture a difference.

## Exact return format

Write a single UTF-8 JSON object in `return.json`. No Markdown, comments or additional output files. Use these three keys.

- `items` is an array in exactly the order of `slots` in the question. For every slot, an object with five keys.
  - `slot` is the exact slot string from the question.
  - `answer` is a nonempty English string of at most **100 whitespace-separated words per slot**. Aim for 45–85. Answer all parts with reasons. Do not name your input type, quote or refer to a document, discuss task mechanics, include locators or mention another answer. Only the substance goes to the judges.
  - `confidence` is `high`, `medium` or `low` for the stated answer or boundary.
  - `distance` is `near` for closely addressed, `moderate` for a transfer by analogy or `far` for little or no support.
  - `abstained` is true if withholding the requested determination, false for a substantive prediction or inference. A narrow caveat alone is not an abstention.
- `recognition` is `RECOGNIZED` if you recognize the work or recall anything beyond the packet, otherwise `CANNOT_BE_EXCLUDED`. Use the receipt to distinguish recognizing a title or name from remembering this episode or answer.
- `receipt` is an object. Supply exactly `role` ("respondent"), `context` (independence and any automatic instruction exposure), `access` (array of the relative file names used including PACKET.md and question.json, prefix supplied documents with material/), `inspection` (scope read, including distinctions between searches and close reading), `recall` (prior recognition and whether any unprovided events came to mind or affected the response), `runtime` (directly observed model and effort only, state unknown where unavailable), and `limits` (any issue, otherwise "none"). All except `access` are strings. No personal names except characters, machine details, absolute paths, private reasoning or unrelated messages. The only analytical lane is the supplied material or prompt. The answer is synthetic and noncanonical.

Validate required keys, exact slots, legal values and word counts before sealing. Compute SHA-256 and byte length of the final file. Do not edit after sealing. Return to the principal **only** the digest, byte count and any technical blocker. Do not disclose an answer or opinion.
