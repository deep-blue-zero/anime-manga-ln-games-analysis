---
title: "Style of Hiroshi Nohara's Lunch — neutral baseline for an independent crew"
series: hiroshi-noharas-lunch
artifact_id: HNL_BLIND_CREW_BASELINE
artifact_type: handoff
generation: HNL-G1
version: "1.0"
status: canonical
authority_scope: "The only project material that an independent crew may receive before its own reading is frozen: two neutral commits, the witness list, the locator rule, the order of opening, the list of what stays closed and what the crew hands back"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01, the assigned corpus"
basis_commit: "46a4b7f57ae57a523501b84ac891701468eaf4ef"
canonical_home: series/hiroshi-noharas-lunch/audits/HNL_BLIND_CREW_BASELINE.md
created: 2026-12-30
last_updated: 2026-12-30
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
recommended_reasoning_class: BOUNDED_STANDARD
---

# Neutral baseline for an independent crew

This page says nothing about the story and nothing about what an earlier reading found. The owner hands over its text as a copy without the front matter. The crew does not open the directory from which the copy was taken, since it belongs to the first crew. The sections on what the crew starts from and on the private channel are addressed to the owner, the others to the crew.

## What the crew starts from

Two states of the project directory are neutral.

- `46a4b7f57ae57a523501b84ac891701468eaf4ef`, of 2026-12-11. It is on `main`. When it was made, only the metadata of the packages were known and no page had been opened. It has a method, an architecture, a source inventory, three empty ledgers, a page on the current state, a review of the setup and a routing descriptor. No reading is authorized in it. What these files say of the format are expectations from the title and from general knowledge of the work, and no observations. They bind nobody. If both crews take up a question that these files put, the common question is no independent finding; only the answers can be one.
- `f2a379cfbf1c4e2fa566104a7ddf5e7d168c4f38`, of 2026-12-28, for one file only, the source inventory `series/hiroshi-noharas-lunch/HNL_SOURCE_INVENTORY.md`. It adds what is purely mechanical: the binding of the fifteen packages, the order of the spine, the direction of reading, the pairing of facing pages and the size of the images. Of the pages it uses the cover, the inner title and printed page numbers of the first volume. Its row HNL-SRC-10 speaks of the run of the first crew and of an open lock; it gives the second crew no authority. The other files of that commit are not handed over, since two of them state what the first crew expected before it began.

Hand over a new, empty folder that is filled in this order, without history. The commands are run at the root of a clone that has both commits; the second is not on `main` before the branch of the first crew is merged. `BLIND` holds the path of the folder, which lies outside every clone and worktree:

```
git archive 46a4b7f57ae57a523501b84ac891701468eaf4ef series/hiroshi-noharas-lunch governance tools | tar -x -C "$BLIND"
git archive f2a379cfbf1c4e2fa566104a7ddf5e7d168c4f38 series/hiroshi-noharas-lunch/HNL_SOURCE_INVENTORY.md | tar -x -C "$BLIND"
```

The general rules of the repository in their present state (`AGENTS.md` and `governance/`) may be added, but without the generated file `governance/MANGA_ANIME_CORPUS_INDEX.md`. The owner's assignment for the independent reading goes with them. Where these rules or the files of the first commit ask for something that this page closes or orders otherwise, this page and the assignment prevail. That concerns above all the current `main`, the branch of the series, `series/registry.json` and the entrypoint it names, the check of the number of images before V07, and the classification of the apparatus before a reading.

## The witnesses

| Witness | Volume | Images | Size in pixels |
| --- | --- | ---: | --- |
| HNL-JP-V01-W01 | V01 | 162 | 844 × 1200; i0002 is 843 × 1200 |
| HNL-JP-V02-W01 | V02 | 162 | 844 × 1200 |
| HNL-JP-V03-W01 | V03 | 162 | 844 × 1200 |
| HNL-JP-V04-W01 | V04 | 162 | 844 × 1200 |
| HNL-JP-V05-W01 | V05 | 162 | 844 × 1200 |
| HNL-JP-V06-W01 | V06 | 162 | 844 × 1200 |
| HNL-JP-V07-W01 | V07 | 168 | 1125 × 1600 |
| HNL-JP-V08-W01 | V08 | 168 | 1125 × 1600 |
| HNL-JP-V09-W01 | V09 | 168 | 1125 × 1600 |
| HNL-JP-V10-W01 | V10 | 168 | 1125 × 1600 |
| HNL-JP-V11-W01 | V11 | 168 | 1125 × 1600 |
| HNL-JP-V12-W01 | V12 | 168 | 1125 × 1600 |
| HNL-JP-V13-W01 | V13 | 168 | 1125 × 1600 |
| HNL-JP-V14-W01 | V14 | 168 | 1125 × 1600 |
| HNL-JP-V15-W01 | V15 | 168 | 1125 × 1600 |

These are 2,484 images in all. The volumes are read in the order of the table. Each is a digital edition of a Japanese collected volume. No other edition, translation, serial version, adaptation, recording, preview or summary belongs to the boundary, and neither does the older comic クレヨンしんちゃん or any other work derived from it. V15 is the last volume supplied. The work is not claimed to end with it.

## Reading direction and locators

Pages, panels and balloons run from right to left. The images of a volume are numbered in the order of the spine of its package, beginning with `i0001` for the first, which stands alone; the others form facing pairs, i0002 on the right with i0003 on the left, i0004 with i0005 and so on; the last image of each volume again stands alone. A locator has the form `V00 i0000 P0`: volume, image and panel in Japanese reading order. It is the short form of the locator in the method of the first commit. The printed page number is given beside it only where the two differ in a way that matters.

## What goes with this page by the private channel

- the page images of the fifteen packages, for reading only, taken out beforehand, one folder per volume, each file named by its image number; the packages themselves stay with the owner, because the navigation lists inside them print the titles of all chapters;
- a list with the digest of each image, to be compared before the first page is opened; the owner compares the digests of the packages when the images are taken out;
- nothing else, and in particular no script of the first crew.

The owner has a script that takes the images out and prints nothing but volume numbers and counts, and the list of digests. None of this is in Git, and none of it is to be put there.

## What stays closed until the last freeze of the crew

- every other state of `series/hiroshi-noharas-lunch/`, on any branch, including a bare list of its files;
- the repository itself in every form: `main`, all other branches, clones, worktrees, and web pages made from it. The crew works only in the unpacked folder;
- the messages of the later commits, the pull requests, their comments and their checks;
- everything that the repository generates or derives from its projects: indexes, registers and assessments of any kind;
- the private folders of the first crew, its scratch folders and loose temporary files, its own copies and montages of the pages, its briefs, the records of all sessions that worked in the repository, and the memory files of their agents;
- pages on the web about the work or about the older comic クレヨンしんちゃん, comments of their authors, advertisements for them, and any adaptation.

A crew that has seen any of this says so in its record, names what it saw and when, and lets the owner decide whether it can go on. Every session of the crew is started in the unpacked folder. A session started inside a clone or worktree is shown the subjects of the latest commits and memory notes before it has done anything. What its members remember of this work, of the older comic クレヨンしんちゃん or of any adaptation is written down before the first volume is opened and is not used.

## The order of opening

The story pages come first, through all fifteen volumes in the order of the table. The apparatus is opened only afterwards: covers, inner titles, colour inserts, tables of contents, introductions of characters, notes, afterwords, bonus pages, previews, extracts from other works, advertisements and colophons, as far as a volume has them. The rule is general and is the same for every volume. The table of contents is i0004 in every volume, and the first story page is i0005; both follow from the navigation data of the packages. Each volume is therefore begun at i0005, and i0005 is first opened alone, without its facing page i0004. In this way the crew meets the title of a chapter only on the chapter itself.

The crew tells the one from the other by itself. A page that proves to be apparatus is closed at once and noted by its locator, and the reading goes on with the next story page. Comic pages that preview a later volume or belong to another work are apparatus too. Story can follow after apparatus, so no volume counts as read before its last image has been reached. What the crew later takes from the apparatus is recorded apart from the story.

## What the crew is asked for

An independent reading of the fifteen volumes, by the method of the first commit or by one of its own, frozen in a form that carries a date and a digest. A repository made from the unpacked folder, with the frozen reading as a commit, is enough. The freeze contains the readings of all chapters, the general findings of the crew and a statement which people, if any, it holds ready for a portrait, with the reasons for and against everyone it has considered.

Portraits, studies or a synthesis of its own are left to the crew. If it wants to write any, it freezes them in the same way before the rest is opened, since that cannot be made up for afterwards. If it wants to test a model of a person, it decides before V01 which volumes or chapters stay closed to the authors of the model, together with everything that the crew writes about them. It chooses them by the number of the volume, or by the volume and the place of the chapter in it, and not by content. If a volume has fewer chapters than that, its last chapter is taken.

The crew reports each freeze to the owner and says whether another will follow. Only after the last one does the owner open the rest.
