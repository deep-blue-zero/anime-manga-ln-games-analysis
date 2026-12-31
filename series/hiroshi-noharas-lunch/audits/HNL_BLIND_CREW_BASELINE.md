---
title: "Style of Hiroshi Nohara's Lunch — neutral baseline for an independent crew"
series: hiroshi-noharas-lunch
artifact_id: HNL_BLIND_CREW_BASELINE
artifact_type: handoff
generation: HNL-G1
version: "1.1"
status: canonical
authority_scope: "The only project material that an independent crew may receive before its own reading is frozen: sixteen listed files from two neutral commits with their digests and the check before the handover, the witness list, the locator rule, the order of opening, the list of what stays closed and what the crew hands back"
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
- `f2a379cfbf1c4e2fa566104a7ddf5e7d168c4f38`, of 2026-12-28, for one file only, the source inventory `series/hiroshi-noharas-lunch/HNL_SOURCE_INVENTORY.md`. It adds what is mechanical: the binding of the fifteen packages, the order of the spine, the direction of reading, the pairing of facing pages, the size of the images and a test that small print can be read. It also gives the credits, the imprint and the publisher. Of the pages it uses only the cover, the inner title and printed page numbers of the first volume. Its row HNL-SRC-10 speaks of the run of the first crew and of an open lock; it gives the second crew no authority. The other files of that commit are not handed over, since two of them state what the first crew expected before it began.

Of these two states and of the rest of the repository the crew receives exactly sixteen files, without history. They are on the list in the script below, each with its SHA-256, the commit it is taken from (`first` or `second`) and its path: seven files of the first commit, the source inventory of the second, and eight general methods and policies to which these files refer, in the state of the first commit. The routing descriptor is not on the list, because the registers of the repository are made from such files and the crew has no use for it.

The script is saved as `packet.sh` outside every clone and worktree and run with bash. `build` is run at the root of a clone that has both commits; the second is not on `main` before the branch of the first crew is merged. It fills a new, empty folder, which also lies outside every clone and worktree, and then checks it. `check` compares every file and folder that it finds, hidden ones included, and every digest with the list. It compares names, kinds and contents. It fails on a file or folder that is extra, missing or altered, on symbolic links and special files, on a list of the wrong length, and on a folder inside a clone or worktree.

```bash
#!/usr/bin/env bash
# bash packet.sh build FOLDER        at the root of a clone: fill a new, empty folder, then check it
# bash packet.sh check FOLDER        anywhere: check a finished folder
# bash packet.sh check IMAGES LIST   anywhere: check the folder of page images against the list of their digests
set -euo pipefail
export LC_ALL=C
first=46a4b7f57ae57a523501b84ac891701468eaf4ef
second=f2a379cfbf1c4e2fa566104a7ddf5e7d168c4f38
allowlist() {
cat <<'END'
b959a113942aeefb884a8c1dac43d2e0d39d02b330e6d357c33fddc2eb157c78 first series/hiroshi-noharas-lunch/CURRENT_STATE_AND_CORPUS_MAP.md
5bd2b9515fa6a027890fe11f0e0fa47a58e8a75a2b35040fdabb77ee70792c7d first series/hiroshi-noharas-lunch/HNL_ANALYTICAL_METHOD.md
40b30bad91fda9213b3b903fffcc944a281a4adafcbd3775b14eeccb546bb01e first series/hiroshi-noharas-lunch/HNL_BOOTSTRAP_REVIEW.md
824fd2ca51304bdaeb2617c65de4c25a83d5dea4b174d83717e2ebf1524395f4 first series/hiroshi-noharas-lunch/HNL_CLAIM_REVISION_LEDGER.md
9c409642c6418bb1e2a8c889d30dab8d9043a177fec48ee073bddef79fd5f480 first series/hiroshi-noharas-lunch/HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md
0b3e118d91027d218d2eac1258d0773d3eb837940781326a9a290fc75a268f6f first series/hiroshi-noharas-lunch/HNL_PERSON_RELATIONSHIP_LEDGER.md
63710ff213f92d04403bfca66770af750f18db8f971d38b09051b74569d3cdb9 first series/hiroshi-noharas-lunch/HNL_SYNTHESIS_ARCHITECTURE.md
05f7fca91bf0a1f5c1ea2ac49431b0cb0637d79e4a5a81070fe8148966c21ea4 second series/hiroshi-noharas-lunch/HNL_SOURCE_INVENTORY.md
13cd976833d715c1e478bfc6c003a6ac78e991eb4193869b75840c60fbaa175d first governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md
91a2b5807078ec215efd7fcc9cf560a69eaa41dde8ac0201486b73fb72ed45de first governance/analytical-methods/GENERIC_MANGA_ANALYTICAL_METHOD.md
492c1ca0fa84eb10528248254450987ffb368ee14b2d4c8f3c2ed68a14e3fa21 first governance/source-policies/ARCHIVE_AUTHORITY_AND_SUPERSESSION_POLICY.md
e9ffc75c60a0ab1d8c6ec98ba240e07bdc3b99c5037dfbec06ff1c8a352b53ef first governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md
2ca2ec93fece1dfc91cc812e7606cd4c0e2309a0acd3315a02515b2d1152670a first governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md
30d6126ff520584cf2fe3d04740f1d66735d7bb867cabe534b6225d90b6d9c98 first governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md
d4df60f84164f697e8247c3db1f203624e9f9128cf70b5459cf3b4f4fca27483 first governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md
ef21ee73312b9ae120b4983b3a43c0b70579e7352959e154303f824cfa3e695c first governance/source-policies/MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md
END
}
fail() { echo "FAIL: $*" >&2; exit 1; }
mode=${1:-}
[ "$mode" = build ] || [ "$mode" = check ] || fail "the first word is build or check"
[ -d "${2:-}" ] || fail "there is no such folder"
folder=$(cd "$2" && pwd -P)
up=$folder
until [ -e "$up/.git" ] || [ -L "$up/.git" ] || [ "$up" = / ]; do up=$(dirname "$up"); done
if [ -e "$up/.git" ] || [ -L "$up/.git" ] || git -C "$folder" rev-parse --git-dir >/dev/null 2>&1; then fail "the folder lies in a clone or worktree"; fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
if [ "$mode" = build ]; then
  [ -z "$(ls -A "$folder")" ] || fail "the folder is not empty"
  allowlist | while read -r sum state path; do
    mkdir -p "$folder/$(dirname "$path")"
    git cat-file blob "${!state}:$path" > "$folder/$path"
  done
fi
if [ -n "${3:-}" ]; then number=2484; awk '{ print "file", $1, $2 }' "$3"; else number=16; allowlist | awk '{ print "file", $1, $3 }'; fi > "$work/list"
awk '{ print; n = split($3, part, "/"); dir = ""; for (i = 1; i < n; i++) { dir = dir part[i]; print "folder", dir; dir = dir "/" } }' "$work/list" | sort -u > "$work/want"
[ "$(grep -c '^file ' "$work/want")" = "$number" ] || fail "the list does not name $number different files"
cd "$folder"
{
  find . -mindepth 1 -type d | sed 's|^\./|folder |'
  find . -type f -exec sha256sum {} + | sed -E 's|^\\?([0-9a-f]{64}) [ *]\./|file \1 |'
  find . -mindepth 1 ! -type d ! -type f | sed 's|^\./|other |'
} | sort > "$work/have"
cat "$work/have"
comm -13 "$work/have" "$work/want" | sed 's/^/ON THE LIST, NOT IN THE FOLDER: /'
comm -23 "$work/have" "$work/want" | sed 's/^/IN THE FOLDER, NOT ON THE LIST: /'
cmp -s "$work/have" "$work/want" || fail "hand nothing over"
echo "PASS: $number files, each with the digest on the list, and nothing else"
```

Immediately before the handover the check is run again on the folder as it will be handed over, and once on the folder of the page images with the list of their digests, which has one line `<SHA-256>  V01/i0001.jpg` for each image, as `sha256sum` prints it. Nothing is handed over unless the last line of the first run begins with `PASS: 16 files` and that of the second with `PASS: 2484 files`. The copy of this page, the assignment and the list of the image digests travel beside the two folders and not in them. The printed listings stay with the owner.

Nothing else of the repository goes along: not `AGENTS.md`, no index, register, report, record of an earlier migration, control file, schema, tool or test, and no later state of a general rule. The general files on the list refer to some of these and to further policies. The crew needs none of them, and a reference to a file that is not in the folder is not followed up. Three of the general files name other projects of the repository, or a character from one, as examples of procedure; none names this work or tells what a reading has found. If a later rule is to bind the crew, the owner puts its wording into the assignment, or adds the file to the list, and one to the number in the script, after it has been read for anything that this page closes, and builds and checks the folder anew.

The owner's assignment for the independent reading says nothing that this page closes. Where the files on the list ask for something that this page closes or orders otherwise, this page and the assignment prevail. That concerns above all the current `main`, the branch of the series, `series/registry.json` and the entrypoint it names, the check of the number of images before V07, and the classification of the apparatus before a reading.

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
- the repository itself in every form: `main`, all other branches, clones, worktrees, and web pages made from it. The crew works only in the folder that it receives;
- the messages of the later commits, the pull requests, their comments and their checks;
- everything that the repository generates or derives from its projects: indexes, registers and assessments of any kind;
- the private folders of the first crew, its scratch folders and loose temporary files, its own copies and montages of the pages, its briefs, the records of all sessions that worked in the repository, and the memory files of their agents;
- pages on the web about the work or about the older comic クレヨンしんちゃん, comments of their authors, advertisements for them, and any adaptation.

A crew that has seen any of this says so in its record, names what it saw and when, and lets the owner decide whether it can go on. Every session of the crew is started in the folder that it receives. A session started inside a clone or worktree is shown the subjects of the latest commits and memory notes before it has done anything. What its members remember of this work, of the older comic クレヨンしんちゃん or of any adaptation is written down before the first volume is opened and is not used.

## The order of opening

The story pages come first, through all fifteen volumes in the order of the table. The apparatus is opened only afterwards: covers, inner titles, colour inserts, tables of contents, introductions of characters, notes, afterwords, bonus pages, previews, extracts from other works, advertisements and colophons, as far as a volume has them. The list is a general precaution and does not say which of these, apart from the table of contents, the volumes contain. The rule is the same for every volume. The table of contents is i0004 in every volume, and the first story page is i0005; both follow from the navigation data of the packages. Each volume is therefore begun at i0005, and i0005 is first opened alone, without its facing page i0004. In this way the crew meets the title of a chapter only on the chapter itself.

The crew tells the one from the other by itself. A page that proves to be apparatus is closed at once and noted by its locator, and the reading goes on with the next story page. Comic pages that preview a later volume or belong to another work are apparatus too. Story can follow after apparatus, so no volume counts as read before its last image has been reached. What the crew later takes from the apparatus is recorded apart from the story.

## What the crew is asked for

An independent reading of the fifteen volumes, by the method of the first commit or by one of its own, frozen in a form that carries a date and a digest. A repository made from the folder that it receives, with the frozen reading as a commit, is enough. The freeze contains the readings of all chapters, the general findings of the crew and a statement which people, if any, it holds ready for a portrait, with the reasons for and against everyone it has considered.

Portraits, studies or a synthesis of its own are left to the crew. If it wants to write any, it freezes them in the same way before the rest is opened, since that cannot be made up for afterwards. If it wants to test a model of a person, it decides before V01 which volumes or chapters stay closed to the authors of the model, together with everything that the crew writes about them. It chooses them by the number of the volume, or by the volume and the place of the chapter in it, and not by content. If a volume has fewer chapters than that, its last chapter is taken.

The crew reports each freeze to the owner and says whether another will follow. Only after the last one does the owner open the rest.
