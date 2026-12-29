#!/usr/bin/env python3
"""Stage the allowlisted GitHub Pages site from one exact commit.

Reads committed bytes only, checks each surface against its release manifest,
and writes nothing but the files named in the allowlist. Prints the staged files
in sha256sum format. Python standard library only; never writes to the checkout.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable, Mapping

PUBLICATION_PATH = "governance/repository-controls/pages-publication.json"
SCHEMA = "anime-manga-ln-games-analysis/pages-publication/v1"
PROVENANCE_SCHEMA = "anime-manga-ln-games-analysis/pages-provenance/v1"
WORKFLOW = ".github/workflows/pages.yml"
REPOSITORY_URL = "https://github.com/deep-blue-zero/anime-manga-ln-games-analysis"
FIELDS = {"schema", "workflow", "production_branch", "surfaces", "generated_files"}
SURFACE_FIELDS = {"id", "title", "source", "release_manifest", "manifest_artifact", "published_path"}
GENERATED = ["index.html", "release.json"]
RELEASE_FIELDS = ("dataset_version", "atlas_version", "release_date")
# Lowercase web paths. Dotfiles, traversal and other file types cannot match.
PUBLISHED_PATH = re.compile(r"(?:[a-z0-9-]+/)*[a-z0-9-]+\.(?:html|json)")
COMMIT = re.compile(r"[0-9a-f]{40}")

Read = Callable[[str], bytes]


def check(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def load_publication(data: bytes) -> dict[str, Any]:
    """Parse the allowlist and refuse any shape or path outside the reviewed contract."""
    publication = json.loads(data.decode("utf-8"))
    check(isinstance(publication, dict) and set(publication) == FIELDS, "Pages allowlist: unexpected fields")
    check(publication["schema"] == SCHEMA and publication["workflow"] == WORKFLOW
          and publication["production_branch"] == "main" and publication["generated_files"] == GENERATED,
          "Pages allowlist: schema, workflow, branch or generated files differ from the contract")
    surfaces = publication["surfaces"]
    check(isinstance(surfaces, list) and bool(surfaces), "Pages allowlist: no surfaces")
    published = list(GENERATED)
    for surface in surfaces:
        check(isinstance(surface, dict) and set(surface) == SURFACE_FIELDS
              and all(isinstance(value, str) and value for value in surface.values()),
              "Pages allowlist: a surface has missing, extra or empty fields")
        check(PUBLISHED_PATH.fullmatch(surface["published_path"]) is not None,
              f"Pages allowlist: invalid published path {surface['published_path']!r}")
        published.append(surface["published_path"])
    check(len(set(published)) == len(published), "Pages allowlist: duplicate published path")
    check(len({surface["id"] for surface in surfaces}) == len(surfaces), "Pages allowlist: duplicate surface id")
    return publication


def release_record(surface: Mapping[str, str], commit: str, read: Read) -> tuple[bytes, dict[str, Any]]:
    """Return one accepted artifact and its provenance, or fail if its manifest disagrees."""
    data = read(surface["source"])
    manifest = json.loads(read(surface["release_manifest"]).decode("utf-8"))
    digest = hashlib.sha256(data).hexdigest()
    pin = manifest.get("artifacts", {}).get(surface["manifest_artifact"])
    check(pin == {"bytes": len(data), "sha256": digest},
          f"{surface['source']}: bytes differ from the accepted release manifest")
    check(all(isinstance(manifest.get(field), str) and manifest[field] for field in RELEASE_FIELDS),
          f"{surface['release_manifest']}: release version or date is missing")
    return data, {
        "id": surface["id"], "title": surface["title"], "published_path": surface["published_path"],
        **{field: manifest[field] for field in RELEASE_FIELDS}, "bytes": len(data), "sha256": digest,
        "source_url": f"{REPOSITORY_URL}/blob/{commit}/{surface['source']}",
        "release_manifest_url": f"{REPOSITORY_URL}/blob/{commit}/{surface['release_manifest']}",
    }


def landing_page(commit: str, records: list[dict[str, Any]]) -> bytes:
    items = []
    for record in records:
        value = {key: html.escape(str(item)) for key, item in record.items()}
        items.append(
            f'<li><a href="{value["published_path"].removesuffix("index.html")}">{value["title"]}</a><br>\n'
            f'Dataset {value["dataset_version"]}, atlas {value["atlas_version"]}, released {value["release_date"]}. '
            f'<a href="{value["source_url"]}">Source file</a> · '
            f'<a href="{value["release_manifest_url"]}">Release manifest</a></li>\n')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Anime, Manga, Light-Novel, and Games Analysis: interactive pages</title>
<style>
:root {{ color-scheme: light dark; }}
body {{ font: 1rem/1.6 system-ui, sans-serif; max-width: 42rem; margin: 3rem auto; padding: 0 1rem; }}
</style>
</head>
<body>
<h1>Interactive pages</h1>
<ul>
{"".join(items)}</ul>
<p>The assessments shown are provisional interpretations. These pages are hosted copies; the
<a href="{REPOSITORY_URL}">repository</a> holds the authoritative data and methods.</p>
<p><a href="{REPOSITORY_URL}/blob/{commit}/LICENSE.md">License</a> ·
<a href="{REPOSITORY_URL}/blob/{commit}/THIRD_PARTY_NOTICES.md">Third-party notices</a> ·
<a href="release.json">Provenance</a> · Published from commit
<a href="{REPOSITORY_URL}/commit/{commit}"><code>{commit[:12]}</code></a></p>
</body>
</html>
""".encode("utf-8")


def render(commit: str, read: Read) -> dict[str, bytes]:
    """Return the complete site as published path -> bytes. Deterministic for one commit."""
    publication = load_publication(read(PUBLICATION_PATH))
    files, records = {}, []
    for surface in publication["surfaces"]:
        files[surface["published_path"]], record = release_record(surface, commit, read)
        records.append(record)
    provenance = {"schema": PROVENANCE_SCHEMA, "source_commit": commit, "surfaces": records}
    files["index.html"] = landing_page(commit, records)
    files["release.json"] = (json.dumps(provenance, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    return files


def check_directory(directory: Path, files: Mapping[str, bytes]) -> None:
    """Require exactly the rendered files: nothing missing, extra, linked or altered."""
    found = {}
    for path in sorted(directory.rglob("*")):
        name = path.relative_to(directory).as_posix()
        check(not path.is_symlink() and (path.is_dir() or path.is_file()), f"Staged site has a link or special file: {name}")
        if path.is_file():
            found[name] = path.read_bytes()
    check(set(found) == set(files), f"Staged site differs from the allowlist: {sorted(set(found) ^ set(files))}")
    for name, data in files.items():
        check(found[name] == data, f"Staged file differs from the accepted bytes: {name}")


def commit_reader(root: Path, commit: str) -> Read:
    """Read regular files from one commit, so an edited checkout cannot reach the site."""
    check(COMMIT.fullmatch(commit) is not None, "--commit must be a full lowercase SHA-1")

    def git(*args: str) -> bytes:
        return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True).stdout

    def read(path: str) -> bytes:
        entry = git("--literal-pathspecs", "ls-tree", commit, "--", path)
        check(entry.startswith(b"100644 blob "), f"Not a regular file in {commit}: {path}")
        return git("cat-file", "blob", f"{commit}:{path}")

    return read


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True, help="full SHA of the accepted main commit")
    parser.add_argument("--output", required=True, type=Path, help="new directory for the staged site")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true", help="only compare an existing staged directory")
    args = parser.parse_args()
    try:
        files = render(args.commit, commit_reader(args.repo, args.commit))
        if not args.check:
            args.output.mkdir(parents=True)  # An existing directory could already hold other files.
            for name, data in files.items():
                target = args.output / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
        check_directory(args.output, files)
    except subprocess.CalledProcessError as exc:
        print(f"FAIL: {exc.stderr.decode('utf-8', 'replace').strip()}", file=sys.stderr)
        return 1
    except (OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    for name, data in sorted(files.items()):
        print(f"{hashlib.sha256(data).hexdigest()}  {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
