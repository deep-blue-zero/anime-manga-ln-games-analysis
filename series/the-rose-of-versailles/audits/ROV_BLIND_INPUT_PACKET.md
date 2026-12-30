---
title: "The Rose of Versailles: input packet for a blind second crew"
series: the-rose-of-versailles
artifact_id: ROV_BLIND_INPUT_PACKET
artifact_type: blind_input_packet
generation: ROV-G1
version: "1.0"
date: 2026-12-30
status: draft_noncurrent
authority_scope: "What a second crew may receive before its own reading is frozen, what is withheld from it, how the export is made, and in what form the crew hands back its work. No finding and no authorization of a run. The independent check for leaks is entered in section 8; the release is the owner's"
source_boundary: "Japanese volumes 01-09 as supplied (ROV-JP-V01-W01 to ROV-JP-V09-W01), by count and page size only"
canonical_home: series/the-rose-of-versailles/audits/ROV_BLIND_INPUT_PACKET.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Input packet for a blind second crew

This packet serves a crew that will read the nine supplied volumes of ベルサイユのばら (*The Rose of Versailles*) without knowing what the first pass found. Until its own reading is frozen, the crew may have a neutral project baseline from before the first volume was read, the locator grammar, the image counts and the way to the pages. It may have nothing that interprets a page: no summary, no finding, no ledger and no review.

The packet itself says nothing about what stands on any page. Sections 1 to 3 and section 8 are for the operator, the person who makes the export for the owner. Sections 4 to 7 are for the crew. The crew may read all of it.

The packet authorizes no reading. The crew's reading is a run of its own and needs its own instruction from the owner, with start, end and scope. The run authorization printed in the baseline inventory belongs to the first pass and gives the second crew no authority.

## 1. What the crew receives

**Four project files, in the version of one commit.** The commit is `828980025a73161855402d47b87165e40230dafa` of 2026-12-28. It is the state in which the first run was opened, before volume 01 was read. All four files are version 1.1.

| Path | Version | Blob | Bytes |
|---|---|---|---|
| `series/the-rose-of-versailles/ROV_ANALYTICAL_METHOD.md` | 1.1 | `946b3d809da49aa9afabf096f6878a6976056ec7` | 23,273 |
| `series/the-rose-of-versailles/ROV_SYNTHESIS_ARCHITECTURE.md` | 1.1 | `30cc1b1bcc1ec50856071683aff8f39cce2d5043` | 36,037 |
| `series/the-rose-of-versailles/ROV_SOURCE_INVENTORY.md` | 1.1 | `e5285c8293f00fea62c42b158d38c26e6f918e69` | 13,626 |
| `series/the-rose-of-versailles/CURRENT_STATE_AND_CORPUS_MAP.md` | 1.1 | `c31ddd85f791a7d7a6507bc3533a4afa45a49f3a` | 6,796 |

The paths stand here as text and not as links, because a link in the repository would open the present version, and the later versions of these files contain findings. When the four were written, the nine colophons had been opened, and one facing pair of volume 01 to test legibility. The files report what the colophons print (section 8), and of the pair only that its lettering can be read.

**General rules of the repository.** They do not name this project. The versions are those of `main` at `0190d9c4474ffa45a2a9d188f9bac4060d59f2c2`, 2026-12-30. If `main` has moved when the packet is released, the operator takes the same paths from the newer commit, searches them for the title of the work and records the commit.

| Path | Version | Blob |
|---|---|---|
| `AGENTS.md` | none given | `854864c9e1803d80b82dfcfed1ce82068401b1ea` |
| `governance/AGENT_ROUTING.md` | none given | `013c0e3c5017f47a05c890ce0f8db6730ed0823f` |
| `governance/analytical-methods/GENERIC_MANGA_ANALYTICAL_METHOD.md` | 1.1 | `c68d6539e21bc71e1a0f5102b79b2d4cd8dc5e9c` |
| `governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md` | 1.4 | `240d2691d4e3e8e52256e644bd3e7055e75fcf60` |
| `governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md` | 1.14 | `09df437efad0680f272a8e8d657b22dd76780281` |
| `governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md` | 1.5 | `14f12562a4fab905350b8e19b591a13cf769e5d7` |
| `governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md` | 1.6 | `151412abd8e30ce5e496c6db77d99ab97bccaa12` |
| `governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md` | 1.3 | `819368ecb863ffc16095f67880a837ae0feaaac3` |
| `governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md` | 2.5 | `579c74e47b38d1816cb3b58ca56a49b88a23bd2b` |
| `governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md` | 1.8 | `63388f17f0191a0cd3d26db962648cf370a6330d` |
| `governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md` | 1.0 | `85c16559b8018da9112b5660c5c2de633f8ab67d` |

**By the private channel:** the page images (section 3), a list with the number, size and digest of each image, and the owner's instruction for the crew. The names that the image files have inside the packages are left out of the list. No script, note or crop of the first pass goes with it.

**This packet.** Nothing else is handed over.

## 2. How the export is made

The crew works from an export and never from a checkout. This packet lies in the same repository as the complete first pass. In a clone or worktree everything withheld is one command away, and an agent that is started there is shown recent commit messages before it has done anything.

The operator runs the following at the root of a clone. `EXPORT` is the path of a new, empty folder outside every clone and worktree. `PACKET_COMMIT` is the commit from which this file is taken.

```sh
B=828980025a73161855402d47b87165e40230dafa
M=0190d9c4474ffa45a2a9d188f9bac4060d59f2c2
S=series/the-rose-of-versailles
P=governance/source-policies

git archive --format=tar "$B" -- \
  "$S/ROV_ANALYTICAL_METHOD.md" "$S/ROV_SYNTHESIS_ARCHITECTURE.md" \
  "$S/ROV_SOURCE_INVENTORY.md" "$S/CURRENT_STATE_AND_CORPUS_MAP.md" \
  | tar -x -C "$EXPORT"

git archive --format=tar "$M" -- \
  AGENTS.md governance/AGENT_ROUTING.md \
  governance/analytical-methods/GENERIC_MANGA_ANALYTICAL_METHOD.md \
  governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md \
  "$P/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md" \
  "$P/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md" \
  "$P/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md" \
  "$P/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md" \
  "$P/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md" \
  "$P/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md" \
  "$P/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md" \
  | tar -x -C "$EXPORT"

git show "$PACKET_COMMIT:$S/audits/ROV_BLIND_INPUT_PACKET.md" \
  > "$EXPORT/ROV_BLIND_INPUT_PACKET.md"
```

Before the folder is handed over the operator checks four things and records the result.

1. The folder holds exactly 16 files: four project files, eleven general files and this packet. There is no `.git` folder and no symbolic link.
2. `git hash-object --no-filters <file>` gives the blob of section 1 for each of the fifteen files. If it does, nothing later has slipped in.
3. Links in the four project files that lead to ledgers and reviews find no target, and neither do many links in the general files. That is intended, and nothing is added to mend it.
4. The environment of the crew has no access to a clone, to the hosting service of the repository, to pages made from it, or to the web, and the agents start in the folder without earlier sessions or stored memory.

The crew may make the folder into a repository of its own in order to date its work.

## 3. The witnesses and the way to the pages

There are nine Japanese digital volumes in two packaging groups, 1,774 images in all. The groups differ in page size.

| Alias | Volume | Images | Last image | Group | Pixels |
|---|---|---:|---|---|---|
| ROV-JP-V01-W01 | V01 | 198 | i0198 | A | 710×1024 |
| ROV-JP-V02-W01 | V02 | 194 | i0194 | A | 710×1024 |
| ROV-JP-V03-W01 | V03 | 211 | i0211 | B | 1065×1536 |
| ROV-JP-V04-W01 | V04 | 199 | i0199 | B | 1065×1536 |
| ROV-JP-V05-W01 | V05 | 205 | i0205 | B | 1065×1536 |
| ROV-JP-V06-W01 | V06 | 165 | i0165 | B | 1065×1536 |
| ROV-JP-V07-W01 | V07 | 193 | i0193 | B | 1065×1536 |
| ROV-JP-V08-W01 | V08 | 199 | i0199 | B | 1065×1536 |
| ROV-JP-V09-W01 | V09 | 210 | i0210 | A | 710×1024 |

Group A has 602 images, group B 1,172.

**Operator.** The packages stay with the operator, since the data inside a package can tell more than its pages do. For each volume the operator

1. binds the alias to one package and compares its digest with the privately recorded one;
2. tests the archive for damage;
3. follows the reading order declared in the package, in which every document has one image, and copies each image unchanged as `V01/i0001.jpg`, `V01/i0002.jpg` and so on, one folder for each volume;
4. compares the number of images with the table and makes the folders read-only.

The images are taken out afresh. Folders that the first pass has used are not handed on, because crops and notes may lie beside them. The operator can hand over the volumes one at a time, each when the entering freeze of the crew for it is dated. That keeps later volumes closed without relying on discipline.

**Crew.** Pages are read from right to left. The first image of a volume stands alone. By the declaration of the packages even image numbers are right-hand pages and odd numbers left-hand pages, so that i0010 on the right faces i0011 on the left. The crew confirms this on the pages before it builds an argument on a facing pair or on a turned page.

The pages are looked at as images by a reader who can read Japanese in them. Text recognition by machine may help to find a page and is no evidence. The crew tests for itself whether lettering, handwriting and ruby are legible in each group, and records the result.

*A limit on images.* In the environment used so far about fifteen page images are the safe amount for one working context. Every page, every page opened again and every enlargement counts as one. An enlargement is made from one region of one page. Several details pasted into one sheet count as many images and not as one. A crew in another environment finds its own limit and records it.

## 4. Locators

The grammar is that of the baseline method. The full form is

`ROV-JP-V01-W01 / V01 / Ch.<verified label or UNKNOWN> / i0001 / p<visible label or NONE> / panel <n> / balloon-or-caption <n>`

| Form | Meaning |
|---|---|
| `V00/i0000 p0` | Short form across volumes: volume, image, panel |
| `i0000 p0 b0` | Short form inside the reading of one volume; `b` is a balloon |
| `c0` | Caption, monologue outside a balloon, or a document inside a panel |
| `/ sfx` | Sign or sound effect |
| `i0000–i0000` | Range |
| `i0000–i0000 / spread` | Facing pages that form one image |
| `/ apparatus`, `/ side` | Matter outside the main story; a side-story unit, if the crew finds one |

Images are counted from one in the order of the package, whatever they contain. Panels are counted in reading order, and doubt about the order is stated. An enlargement keeps its page and the coordinates of the region. The image number is always given. A printed page number is a visible label beside it and does not replace it.

## 5. What stays closed until the crew's last freeze

**In this project**

- every version of the four files other than the one named in section 1;
- the three ledgers in every version, the baseline included, and all files of rows made from them;
- the folders `readings/`, `checkpoints/`, `studies/`, `reconstruction/` and `audits/`, with this packet as the one exception, and also a bare list of the files in them;
- the producer review from the bootstrap of the project, because it contains a note on what its author knew of the work beforehand;
- every map of the contents of a volume, every record on the edition later than the one in the baseline inventory, and every conclusion drawn from such records;
- the routing descriptor of the project.

**In the repository and around it**

- the branch on which the first pass stands, its name, its commit messages, and any pull request, comment or check that belongs to it. The name is not given here, and whoever hands over the packet does not give it either;
- everything generated from the projects: the corpus index in `governance/`, `series/README.md`, `series/registry.json`, the character registries and indexes, the assessments under `studies/`, and web pages made from any of these;
- all other series and studies, and among them the related project that the baseline names. No evidence passes between projects;
- the working material of the first pass: page notes, crops, prompts, records of sessions, and memory files of agents.

**Outside**

- adaptations, translations, other editions, serialization, side stories sold apart, interviews, reviews, summaries, reference works on the work or its period, and the web.

A member of the crew who sees any of this, or remembers having taken part in the first pass, says at once in the record what was seen and when. The owner decides whether that member goes on. Finding out what the first pass concluded is not a way to settle a doubt. The doubt stays open.

## 6. Order of work

The baseline method and architecture govern, and the general rules beside them. Where one of them asks for something that this packet closes, such as the current `main`, the current entrypoint, a ledger of the project or an index, this packet and the owner's instruction prevail.

1. Before the four project files and the first image are opened, every participant writes down in general sentences what he or she already knows and expects of the work, its adaptations and its period. This packet may be read before that. The four files say what the work was expected to contain, and the record is to show what each participant knew without them.
2. For each volume in order: an entering freeze, the reading by the roles of the standing configuration in separate contexts, the exchange and settlement of findings, and the closing record. No page of a later volume is opened before.
3. The review of the architecture after the first volume, the comparison of the two groups before volumes 03 and 09, and the checkpoints of the baseline are held by the crew itself, from its own pages.
4. What a volume contains besides its story the crew finds out and classifies itself, by the rule of the method.
5. After V09 comes the last freeze. If the crew wants to write studies, portraits or a synthesis of its own, it freezes them as well before anything withheld is opened.

If both crews take up a question that the baseline itself puts, their agreement on the question is no independent finding. Only their answers can be one. The same holds for every subject that the baseline names as expected (section 8). That both crews find it in the volumes, or find it important, is no agreement of independent readers.

## 7. What the crew hands back

All records are Markdown, in English, with each Japanese quotation followed at once by its English translation in parentheses. The IDs of the crew carry a `B` after the project key, for a claim `ROV-B-C` and a number, so that its records can never be mistaken for others.

| Output | Form |
|---|---|
| Exposure record | Participant, date, what was known before, in general sentences; later additions with date |
| Entering freeze, one for each volume | Knowledge, open questions and expectations before the volume is opened, with date |
| Reading, one for each volume | Witness and coverage; synopsis of the volume; argument and strongest rival; exit state, as the method orders |
| Closing record, one for each volume | Participants, separation of their contexts, images opened by each, findings and their settlement, what stays open |
| Records | The rows below, by volume |
| Freeze list | `path \| bytes \| SHA-256` for every file, with date and, where there is one, the commit |

| Record | Fields |
|---|---|
| Person | ID; name as printed, with ruby; Latin form, PRINTED or PROJECT_FORM; first locator; doubt about identity |
| State | ID; person; horizon; depicted time; what is the case; cause of the change; evidence label and confidence; locators; counterevidence |
| Knowledge | ID; person; what is known; KNOWS, BELIEVES, SUSPECTS, UNAWARE, MISINFORMED, CONCEALS or UNKNOWN; how it was learned; what the reader knows; locators |
| Relationship, one direction | ID; from; to; horizon; what is said; what is done; the answer; inference and confidence; locators |
| Address and expression | ID; speaker; hearer; situation; wording as printed; gloss; channel; locators |
| Page form | ID; locator; feature; proposed effect; rival account; pages checked |
| Claim | ID; one proposition that names its persons; evidence label and confidence; ground; locators with the volume; counterevidence; strongest alternative; what would refute it; horizon; status |
| Revision | ID; claim; date; old wording; transition; new wording; horizon; reason |
| Question | ID; horizon at which it opened; issue; answers possible then; what would decide it; outcome |

These are the least that a later comparison needs. The architecture names further homes, and the crew decides after its first volume which of them its own pages require.

The crew reports each freeze to the operator by date, commit and digest of the freeze list, without its content, and says whether another will follow. Only after the last one does the owner open the first pass to the crew. From then on both passes are changed by dated revision only, and every difference is settled on the pages.

## 8. Independent check before release

The check was made on 2026-12-30 by a reader who wrote neither this packet nor the first pass. The packet goes out when the owner releases it and not before.

**What was asked.** Does a line of the four baseline files or of this packet give a blind crew an interpretation, a finding, an outcome, the fate of a person, or an expectation about content?

**What was found.** No line interprets a page. None tells an outcome or the fate of a person: the lines that speak of outcomes known from outside (method 44, 70 and 82; architecture 88, 113, 149 and 170) only forbid their use and name none. There is one finding, the edition record in line 102 of the inventory. It rests on the publisher's data of the nine volumes and says nothing about the story.

There are many expectations. They say what the work was expected to contain, from general knowledge and before a page was read. Most are marked as such. Line 48 of the method is not: it states as a fact in what script the page gives names. The line numbers are those of the blobs in section 1.

| File | Lines that state an expectation outright | Lines whose wording is shaped by one |
|---|---|---|
| Method | 24, 34, 38, 48, 52, 60, 92 | 40, 44, 54, 56, 62, 68, 70, 74, 76, 78, 80, 82, 84, 86, 88, 94, 98, 100, 102, 118, 128, 130 |
| Architecture | 28, 40, 44, 46, 123 | 26, 30, 38, 55, 62, 76, 77, 79–88, 92, 94, 95, 97–100, 111, 113, 121, 125, 127, 135, 144, 149, 162, 164, 170, 176, 184 |
| Inventory | 37, 57, 73, 74 | 53, 72, 75 |
| Entrypoint | 49, 63 | 53, 56, 57, 61 |

| Course | For it | Against it |
|---|---|---|
| Release the files as they are. Chosen by the reader of this check | The crew will hardly consist of readers who know nothing of the work. The sentences warn against outside knowledge and assert nothing about a page, but for line 48 of the method. Both crews work by one text | Subjects named there cannot count as found independently |
| Replace the lines of the first column by “[line withheld]” | Removes the open statements | The second column names the same subjects, so that little is gained. Several of the lines also hold rules that the crew needs. The blobs no longer match, and the operator records new digests |
| Withhold method and architecture and give the crew the generic manga method alone | The cleanest baseline | The crew needs an architecture of its own before it starts, and the comparison becomes harder |

**The decision.** No line is withheld. Two conditions go with it and stand in section 6: every participant records what he or she knows before opening the four files, and a subject that the baseline names as expected never counts as found independently. Whoever compares the two passes uses the table of lines for this. Line 111 of the architecture weighs most in practice, because it tells the specialist by default what kind of sequence to look for. The first pass began with the same line, so that a like choice of sequences is no agreement either. The owner can still take another course at the release.

| Item | Result |
|---|---|
| Decision on the lines above | No line withheld, with the two conditions; open to the owner's confirmation |
| This packet names no finding, person of the work, scene, thesis, class of page or branch of the first pass | Confirmed; read in full |
| The export holds the 16 files with the blobs of section 1 | On trial, 15 files with the blobs of section 1 and no link among them; this packet is the sixteenth. None of the eleven general files names the work, its creator or this project. The operator repeats the check with the real export |
| Checked by, date | The independent reader of the closeout documents, a separate working context of the provider's model, 2026-12-30. What this reader changed in sections 2, 6, 7 and 8 was afterwards read by a second independent reader, who found no leak and corrected two sentences in section 1 and one cell of this table |
