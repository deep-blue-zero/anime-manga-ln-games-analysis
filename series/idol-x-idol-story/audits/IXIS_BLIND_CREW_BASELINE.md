---
title: "IDOL x IDOL STORY! — Neutral baseline for an independent crew"
series: idol-x-idol-story
artifact_id: IXIS_BLIND_CREW_BASELINE
artifact_type: handoff
generation: IXIS-G1
version: "1.1"
status: canonical
authority_scope: "The only project material that an independent crew may receive before its own reading is frozen: a neutral commit, the witness list, the locator rule and the list of what stays closed"
source_boundary: "Japanese collected volumes V01 to V12 (IXIS-JP-V01-W01 to IXIS-JP-V12-W01), the assigned corpus"
basis_commit: "9eb67bb6658418caf072941785c9e7ce7da2e19a"
canonical_home: series/idol-x-idol-story/audits/IXIS_BLIND_CREW_BASELINE.md
created: 2026-12-29
last_updated: 2026-12-29
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
recommended_reasoning_class: BOUNDED_STANDARD
---

# Neutral baseline for an independent crew

This page says nothing about the story and nothing about what an earlier reading found. The owner hands over its text as a copy without the front matter. The crew does not receive the path: the page lies in a directory of the first crew, where the names of the other files already disclose results.

## The commit to start from

`9eb67bb6658418caf072941785c9e7ce7da2e19a`, of 2026-12-12, 09:05 UTC. It is on `main`. When it was made, the metadata of the packages were known and no page had been opened. The project then has a method, an architecture, a source inventory, three empty ledgers, a page on the current state, a review of the setup and a routing descriptor. No reading is authorized in it. What these files say of the format, of the surplus images of V02 and of the apparatus are expectations and gaps, and no observations.

Hand over three directories of that commit in an empty folder, without history:

```
git archive 9eb67bb6658418caf072941785c9e7ce7da2e19a series/idol-x-idol-story governance tools | tar -x -C <empty folder>
```

The general rules of the repository in their present state (`AGENTS.md` and `governance/`) may be added, but without the generated file `governance/MANGA_ANIME_CORPUS_INDEX.md`. The owner's assignment for the independent reading goes with them.

## The witnesses

| Witness | Volume | Images |
| --- | --- | ---: |
| IXIS-JP-V01-W01 | V01 | 203 |
| IXIS-JP-V02-W01 | V02 | 217 |
| IXIS-JP-V03-W01 | V03 | 203 |
| IXIS-JP-V04-W01 | V04 | 203 |
| IXIS-JP-V05-W01 | V05 | 203 |
| IXIS-JP-V06-W01 | V06 | 203 |
| IXIS-JP-V07-W01 | V07 | 203 |
| IXIS-JP-V08-W01 | V08 | 203 |
| IXIS-JP-V09-W01 | V09 | 203 |
| IXIS-JP-V10-W01 | V10 | 203 |
| IXIS-JP-V11-W01 | V11 | 203 |
| IXIS-JP-V12-W01 | V12 | 203 |

These are 2,450 images in all, each of 1350 × 1920 pixels. The volumes are read in the order of the table. Each is a digital edition of a Japanese collected volume. No other edition, translation, serial version, adaptation, recording, preview or summary belongs to the boundary. V12 is the last volume supplied; whether the work ends with it was not checked.

## Reading direction and locators

Pages, panels and balloons run from right to left. The images of a volume are numbered in the order of the spine of its package, beginning with `i0001` for the first. The package also says on which side of an opening an image stands.

```
IXIS-JP-V01-W01 / V01 / Ep.<verified label or UNKNOWN> / i0001 / p<visible label or NONE> / strip <n or NONE> / panel <n> / balloon <n>
```

`p` is the page number as printed, where one is visible. Outside verified strips the place is given by chapter or scene and by a span of images, with `strip NONE`. The short form `V01 i0001 P1` names volume, image and panel.

## What goes with this page by the private channel

- the twelve packages, for reading only;
- the digest of each package and of each image, to be compared before the first page is opened;
- the script that takes the images out of the packages and the script that checks the binding.

None of this is in Git, and none of it is to be put there.

## What stays closed until the crew has frozen its own reading

- every state of `series/idol-x-idol-story/` later than the commit above, on any branch, including a bare list of its files;
- `main` after that directory has been merged, and the branch of the same name on the remote;
- the messages of the later commits, the pull requests, their comments and their checks;
- everything that the repository generates or derives from its projects: indexes, registers and assessments of any kind;
- the private folder of the first crew, its scratch folders, its briefs, the records of its sessions and the memory files of its agents;
- pages on the web about the work, its author's comments on it, and advertisements for it.

A crew that has seen any of this says so in its record, names what it saw and when, and lets the owner decide whether it can go on.

## The order of opening

The story pages come first, through all twelve volumes in the order of the table. The apparatus is opened only afterwards: covers, inserts, profiles, afterwords, bonus strips, guest pages, previews and colophons. The rule is general and is the same for every volume.

The crew tells the one from the other by itself. A page that proves to be apparatus is closed at once and noted by its locator, and the reading goes on with the next story page. What the crew later takes from the apparatus is recorded apart from the story.

## What the crew is asked for

An independent reading of the twelve volumes, by the method of the commit or by one of its own, frozen in a form that carries a date and a digest. A repository made from the unpacked folder, with the frozen reading as a commit, is enough. The crew reports the freeze to the owner. Only then does the owner open the rest.
