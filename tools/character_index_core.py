#!/usr/bin/env python3
"""Shared fail-closed primitives for Character Index v2.

This module deliberately keeps repository policy separate from presentation.  It
never normalizes stored data in place, never hashes worktree bytes as evidence,
and never treats prose as authority.
"""

from __future__ import annotations

import functools
import hashlib
import io
import json
import os
import re
import subprocess
import time
import unicodedata
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any, Iterable, Mapping, MutableMapping, Sequence


UNICODE_VERSION = "15.0.0"
CANONICALIZATION_PROFILE = "CHARACTER_INDEX_V2_C14N_1"
EVIDENCE_SET_ALGORITHM = "CHARACTER_EVIDENCE_SET_V1"
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
ENTITY_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*:[a-z0-9][a-z0-9-]*$")
SUBJECT_ID_RE = re.compile(
    r"^[a-z0-9][a-z0-9-]*:[a-z0-9][a-z0-9-]*@[a-z0-9][a-z0-9-]*$"
)
EVIDENCE_REF_RE = re.compile(
    r"^[a-z0-9][a-z0-9-]*:[a-z0-9][a-z0-9-]*@[a-z0-9][a-z0-9-]*#[a-z0-9][a-z0-9-]*$"
)
FULL_COMMIT_RE = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
AUTHORITY_STATUSES = {
    "canonical",
    "active_provisional",
    "draft_noncurrent",
    "superseded",
    "historical_legacy",
}
AUTHORITY_KEYS = {
    "status",
    "supersedes",
    "superseded_by",
    "do_not_use_as_current_authority",
}
# Projects whose subjects are real people. Automation made for fictional
# characters skips them: nobody in them is enrolled, reconstructed or scored, and
# none of their files is evidence about a character. They remain analytical
# projects for everything else, such as routing, authority and validation. The
# rule is specified in ``characters/README.md``, "Real people".
REAL_PEOPLE_ROOTS = ("studies/historical-ethical-agents/",)
ANALYTICAL_DIMENSIONS = {
    "BEHAVIOR",
    "PSYCHOLOGY",
    "SPEECH",
    "ETHICS",
    "RELATIONSHIPS",
    "IDEOLOGY",
    "DECISION_MAKING",
}
RECONSTRUCTION_DIMENSIONS = {
    "PSYCHOLOGICAL_MODEL",
    "LONGITUDINAL_STATE",
    "VOICE_REGISTER",
    "MUNDANE_BEHAVIOR",
    "RELATIONSHIP_CONDITIONING",
    "INTERIORITY",
    "CONFLICT_BEHAVIOR",
    "ETHICAL_DELIBERATION",
    "HUMOR_PLAY",
    "SOURCE_COMPLETENESS",
    "NEGATIVE_EVIDENCE",
    "TEMPORAL_SPECIFICITY",
}
SCENARIO_CATEGORIES = {
    "DIALOGUE",
    "CROSS_SCENARIO",
    "MUNDANE_SOCIAL",
    "ETHICAL_DELIBERATION",
    "ROMANCE_RELATIONSHIP",
    "PROFESSIONAL_CONTEXT",
}
LFS_PREFIXES = (
    b"version https://git-lfs.github.com/spec/v1\n",
    b"version https://git-lfs.github.com/spec/v1\r\n",
)


class DomainError(ValueError):
    """A deterministic validation or resolution failure."""


def require_unicode_profile() -> None:
    if unicodedata.unidata_version != UNICODE_VERSION:
        raise DomainError(
            f"{CANONICALIZATION_PROFILE} requires Unicode {UNICODE_VERSION}; "
            f"runtime exposes {unicodedata.unidata_version}"
        )


def _reject_surrogates(value: str, label: str) -> None:
    try:
        value.encode("utf-8", "strict")
    except UnicodeEncodeError as exc:
        raise DomainError(f"{label}: lone surrogate is prohibited") from exc


def require_nfc(value: str, label: str) -> None:
    require_unicode_profile()
    _reject_surrogates(value, label)
    if unicodedata.normalize("NFC", value) != value:
        raise DomainError(f"{label}: stored string is not Unicode NFC")


def fold(value: str) -> str:
    require_nfc(value, "comparison value")
    return unicodedata.normalize("NFC", value.casefold())


def sort_key(value: str) -> tuple[bytes, bytes]:
    require_nfc(value, "sort value")
    return (fold(value).encode("utf-8"), value.encode("utf-8"))


def validate_nfc_tree(value: Any, label: str = "$") -> None:
    if isinstance(value, str):
        require_nfc(value, label)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            validate_nfc_tree(item, f"{label}[{index}]")
    elif isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise DomainError(f"{label}: JSON object key is not a string")
            require_nfc(key, f"{label}.<key>")
            validate_nfc_tree(item, f"{label}.{key}")


def _no_duplicate_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise DomainError(f"duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def decode_json(data: bytes, label: str) -> Any:
    if data.startswith(b"\xef\xbb\xbf"):
        raise DomainError(f"{label}: UTF-8 BOM is prohibited")
    if b"\r" in data:
        raise DomainError(f"{label}: CR/CRLF is prohibited; use LF")
    try:
        text = data.decode("utf-8", "strict")
    except UnicodeDecodeError as exc:
        raise DomainError(f"{label}: invalid UTF-8: {exc}") from exc
    try:
        value = json.loads(text, object_pairs_hook=_no_duplicate_object)
    except (json.JSONDecodeError, DomainError) as exc:
        raise DomainError(f"{label}: invalid JSON: {exc}") from exc
    validate_nfc_tree(value, label)
    return value


def load_json(path: Path) -> Any:
    return decode_json(path.read_bytes(), str(path))


def decode_jsonl_with_lines(
    data: bytes, label: str
) -> list[tuple[int, dict[str, Any]]]:
    if data.startswith(b"\xef\xbb\xbf"):
        raise DomainError(f"{label}: UTF-8 BOM is prohibited")
    if b"\r" in data:
        raise DomainError(f"{label}: CR/CRLF is prohibited; use LF")
    try:
        text = data.decode("utf-8", "strict")
    except UnicodeDecodeError as exc:
        raise DomainError(f"{label}: invalid UTF-8: {exc}") from exc
    records: list[tuple[int, dict[str, Any]]] = []
    for line_number, raw in enumerate(text.split("\n"), 1):
        if not raw.strip():
            continue
        try:
            value = json.loads(raw, object_pairs_hook=_no_duplicate_object)
        except (json.JSONDecodeError, DomainError) as exc:
            raise DomainError(f"{label}:{line_number}: invalid JSON object: {exc}") from exc
        if not isinstance(value, dict):
            raise DomainError(f"{label}:{line_number}: each nonblank line must be one object")
        validate_nfc_tree(value, f"{label}:{line_number}")
        records.append((line_number, value))
    return records


def decode_jsonl(data: bytes, label: str) -> list[dict[str, Any]]:
    return [record for _line_number, record in decode_jsonl_with_lines(data, label)]


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    return decode_jsonl(path.read_bytes(), str(path))


def canonical_json_bytes(value: Any) -> bytes:
    """RFC 8785 serialization for the frozen string/array/object/null profile.

    The evidence envelope deliberately contains no JSON numbers.  Rejecting
    numbers here avoids claiming a general-purpose JCS number implementation.
    Boolean values are also outside the frozen envelope profile.
    """

    def check(item: Any, label: str) -> None:
        if item is None or isinstance(item, str):
            if isinstance(item, str):
                require_nfc(item, label)
            return
        if isinstance(item, bool) or isinstance(item, (int, float)):
            raise DomainError(f"{label}: number/boolean is outside restricted RFC 8785 profile")
        if isinstance(item, list):
            for index, child in enumerate(item):
                check(child, f"{label}[{index}]")
            return
        if isinstance(item, dict):
            for key, child in item.items():
                if not isinstance(key, str):
                    raise DomainError(f"{label}: object key is not a string")
                require_nfc(key, f"{label}.<key>")
                check(child, f"{label}.{key}")
            return
        raise DomainError(f"{label}: unsupported JSON type {type(item).__name__}")

    check(value, "$")
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


def evidence_set_digest(entries: Sequence[Mapping[str, Any]]) -> tuple[str, bytes]:
    normalized: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    required = {
        "analysis_subject_id",
        "anchor",
        "artifact_sha256",
        "evidence_id",
        "repository_path",
    }
    for index, raw in enumerate(entries):
        if set(raw) != required:
            raise DomainError(f"evidence entry {index}: fields must be exactly {sorted(required)}")
        subject = raw["analysis_subject_id"]
        evidence_id = raw["evidence_id"]
        artifact_hash = raw["artifact_sha256"]
        anchor = raw["anchor"]
        path = raw["repository_path"]
        if not isinstance(subject, str) or not SUBJECT_ID_RE.fullmatch(subject):
            raise DomainError(f"evidence entry {index}: invalid analysis_subject_id")
        if not isinstance(evidence_id, str) or not ID_RE.fullmatch(evidence_id):
            raise DomainError(f"evidence entry {index}: invalid evidence_id")
        if not isinstance(artifact_hash, str) or not HEX64_RE.fullmatch(artifact_hash):
            raise DomainError(f"evidence entry {index}: invalid artifact_sha256")
        if anchor is not None:
            if not isinstance(anchor, str):
                raise DomainError(f"evidence entry {index}: invalid anchor")
            validate_anchor(anchor)
        if not isinstance(path, str):
            raise DomainError(f"evidence entry {index}: repository_path is not a string")
        validate_character_evidence_path(path)
        key = (subject, evidence_id)
        if key in seen:
            raise DomainError(f"duplicate evidence identity: {subject}#{evidence_id}")
        seen.add(key)
        normalized.append(dict(raw))
    normalized.sort(
        key=lambda item: (
            sort_key(item["analysis_subject_id"]),
            sort_key(item["evidence_id"]),
            item["analysis_subject_id"].encode("ascii"),
            item["evidence_id"].encode("ascii"),
        )
    )
    envelope = {
        "canonicalization": EVIDENCE_SET_ALGORITHM,
        "evidence": normalized,
        "hash_algorithm": "SHA-256",
        "unicode_version": UNICODE_VERSION,
    }
    serialized = canonical_json_bytes(envelope)
    return hashlib.sha256(serialized).hexdigest(), serialized


def validate_repository_path(path: str, roots: tuple[str, ...] | None = None) -> None:
    require_nfc(path, "repository path")
    if (
        not path
        or path.startswith("/")
        or "\\" in path
        or "://" in path
        or "#" in path
    ):
        raise DomainError(f"unsafe repository path: {path!r}")
    if any(unicodedata.category(char) == "Cc" for char in path):
        raise DomainError(f"control character in repository path: {path!r}")
    raw_parts = path.split("/")
    if any(part in {"", ".", ".."} for part in raw_parts):
        raise DomainError(f"unsafe repository path: {path!r}")
    parts = PurePosixPath(path).parts
    if any(any(char in '<>:"\\|?*' for char in part) for part in parts):
        raise DomainError(f"Windows-unsafe character in repository path: {path!r}")
    if roots and not path.startswith(roots):
        raise DomainError(f"path is outside governed roots {roots}: {path!r}")


def validate_evidence_path(path: str) -> None:
    validate_repository_path(path, ("series/", "studies/"))


def concerns_real_people(path: str) -> bool:
    """Whether a path belongs to a project that character automation must skip."""

    return path.startswith(REAL_PEOPLE_ROOTS)


def validate_character_evidence_path(path: str) -> None:
    """An evidence path that may also support a claim about a fictional character."""

    validate_evidence_path(path)
    if concerns_real_people(path):
        raise DomainError(f"{path}: a study of real people is never evidence about a character")


def validate_anchor(anchor: str) -> None:
    require_nfc(anchor, "anchor")
    if (
        not anchor
        or "#" in anchor
        or any(char.isspace() for char in anchor)
        or any(unicodedata.category(char) == "Cc" for char in anchor)
    ):
        raise DomainError("anchor must be nonempty NFC without '#', controls, or whitespace")


def parse_evidence_ref(value: str) -> tuple[str, str]:
    if not isinstance(value, str) or not EVIDENCE_REF_RE.fullmatch(value) or value.count("#") != 1:
        raise DomainError(f"invalid evidence reference: {value!r}")
    return tuple(value.split("#", 1))  # type: ignore[return-value]


def evidence_ref_sort_key(value: str) -> tuple[Any, ...]:
    subject, evidence_id = parse_evidence_ref(value)
    return (sort_key(subject), sort_key(evidence_id), value.encode("ascii"))


GIT_METRICS: Counter[str] = Counter()


@functools.cache
def git_supports_no_lazy_fetch() -> bool:
    return subprocess.run(["git", "--no-lazy-fetch", "version"],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0


def local_git(root: Path) -> list[str]:
    """Git confined to objects already present, with no object replacement.

    Older Git has no --no-lazy-fetch, but only a promisor remote can fetch
    lazily, so it runs only where none is configured and fails closed otherwise.
    """
    if git_supports_no_lazy_fetch():
        return ["git", "--no-lazy-fetch", "--no-replace-objects", "-C", str(root)]
    promisor = subprocess.run(
        ["git", "-C", str(root), "config", "--get-regexp", r"^(extensions\.partialclone|remote\..*\.promisor)$"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if promisor.returncode not in (0, 1) or promisor.stdout.strip():
        raise DomainError("This Git cannot disable lazy fetching, and the repository may fetch objects from a promisor remote")
    return ["git", "--no-replace-objects", "-C", str(root)]


def run_git(root: Path, *args: str, input_bytes: bytes | None = None) -> bytes:
    started = time.perf_counter()
    GIT_METRICS["processes"] += 1
    try:
        return subprocess.check_output(
            # Evidence must be local and bound to the requested object IDs.
            [*local_git(root), *args],
            input=input_bytes,
            stderr=subprocess.PIPE,
        )
    except subprocess.CalledProcessError as exc:
        detail = exc.stderr.decode("utf-8", "replace").strip()
        raise DomainError(f"git {' '.join(args)} failed: {detail}") from exc
    finally:
        GIT_METRICS["seconds"] += time.perf_counter() - started


def read_blob_objects(
    root: Path,
    object_ids: Iterable[str],
    *,
    cache: MutableMapping[str, bytes] | None = None,
) -> dict[str, bytes]:
    """Read raw blobs in one Git process, preserving exact byte boundaries.

    Communicate through subprocess.check_output so input, output and stderr are
    drained without a pipe deadlock. Only object IDs enter the batch protocol;
    paths, filters and symlink traversal are never interpreted by cat-file.
    Deduplication is confined to this acquisition, including mutable indexes,
    unless the caller supplies ``cache``: a mapping it owns, keyed by object ID
    and holding only bytes this function verified against that ID. Content
    addressing makes those bytes immutable, so serving them again reads the
    same object a fresh ``cat-file`` would return.
    """
    requested = list(object_ids)
    if any(not isinstance(oid, str) or not FULL_COMMIT_RE.fullmatch(oid) for oid in requested):
        raise DomainError("blob request requires full lower-case object IDs")
    unique = list(dict.fromkeys(requested))
    if not unique:
        return {}
    GIT_METRICS["blob_requests"] += len(requested)
    GIT_METRICS["duplicate_blob_reads_avoided"] += len(requested) - len(unique)
    blobs: dict[str, bytes] = {}
    pending = unique
    if cache is not None:
        pending = []
        for oid in unique:
            cached = cache.get(oid)
            if cached is None:
                pending.append(oid)
            else:
                blobs[oid] = cached
        GIT_METRICS["cached_blob_reads"] += len(unique) - len(pending)
    GIT_METRICS["unique_blob_reads"] += len(pending)
    if not pending:
        return blobs
    raw = run_git(root, "cat-file", "--batch", input_bytes=("\n".join(pending) + "\n").encode("ascii"))
    stream = io.BytesIO(raw)
    for oid in pending:
        header = stream.readline()
        match = re.fullmatch(rb"([0-9a-f]{40}|[0-9a-f]{64}) blob (0|[1-9][0-9]*)\n", header)
        if match is None or match[1].decode("ascii") != oid:
            raise DomainError("missing, nonblob or mismatched Git batch object")
        size = int(match[2])
        if size > len(raw):
            raise DomainError("truncated Git batch blob response")
        data = stream.read(size)
        if len(data) != size or stream.read(1) != b"\n":
            raise DomainError("truncated Git batch blob response")
        digest = hashlib.new("sha1" if len(oid) == 40 else "sha256")
        digest.update(b"blob " + str(size).encode("ascii") + b"\0")
        digest.update(data)
        if digest.hexdigest() != oid:
            raise DomainError("Git batch blob bytes do not match the requested object ID")
        blobs[oid] = data
        if cache is not None:
            cache[oid] = data
        GIT_METRICS["blob_bytes"] += size
    if stream.read(1):
        raise DomainError("unexpected trailing Git batch output")
    return blobs


@dataclass(frozen=True)
class SnapshotEntry:
    path: str
    mode: str
    data: bytes
    tracked: bool = True

    @property
    def qualifies_as_evidence(self) -> bool:
        return (
            self.tracked
            and self.mode == "100644"
            and not self.data.startswith(LFS_PREFIXES)
        )


class GitSnapshot:
    """Exact entries from a commit/index, or a directly enumerated worktree view."""

    def __init__(self, root: Path, identity: str, entries: Mapping[str, SnapshotEntry]):
        self.root = root
        self.identity = identity
        self.entries = dict(entries)

    @classmethod
    def from_commit(
        cls,
        root: Path,
        commit: str,
        *,
        paths: Iterable[str] | None = None,
        prefixes: Iterable[str] = (),
        blob_cache: MutableMapping[str, bytes] | None = None,
    ) -> "GitSnapshot":
        """Load one commit; ``blob_cache`` lets a caller share verified blobs across commits.

        With ``paths``, ``prefixes`` additionally selects every entry under each
        directory prefix (ending in ``/``).
        """

        if not FULL_COMMIT_RE.fullmatch(commit):
            raise DomainError("basis commit must be a full lower-case 40- or 64-hex object ID")
        object_format = run_git(root, "rev-parse", "--show-object-format").decode().strip()
        expected_length = 40 if object_format == "sha1" else 64 if object_format == "sha256" else 0
        if len(commit) != expected_length:
            raise DomainError(f"basis commit length does not match repository object format {object_format}")
        if run_git(root, "cat-file", "-t", commit).decode().strip() != "commit":
            raise DomainError("basis object is not a commit")
        # A seal needs exact named historical blobs, not the whole corpus.
        # Literal pathspecs and the exact membership filter also handle names
        # containing Git pathspec syntax without selecting siblings/children.
        selected = None if paths is None else set(paths)
        selected_prefixes = tuple(sorted(set(prefixes)))
        if selected is not None:
            for path in selected:
                validate_repository_path(path)
        for prefix in selected_prefixes:
            if selected is None or not prefix.endswith("/"):
                raise DomainError("snapshot prefixes must end in / and accompany paths")
            validate_repository_path(prefix.rstrip("/"))
        pathspecs = (
            []
            if selected is None
            else ["--", *sorted(selected | {prefix.rstrip("/") for prefix in selected_prefixes})]
        )
        raw = (
            b"" if selected == set() and not selected_prefixes else run_git(
                root, "--literal-pathspecs", "ls-tree", "-r", "-z", "--full-tree", commit,
                *pathspecs,
            )
        )
        rows = []
        for item in raw.split(b"\0"):
            if not item:
                continue
            metadata, raw_path = item.split(b"\t", 1)
            mode, kind, oid = metadata.decode("ascii").split(" ")
            path = raw_path.decode("utf-8", "strict")
            if (
                selected is not None
                and path not in selected
                and not path.startswith(selected_prefixes)
            ):
                continue
            rows.append((path, mode, kind, oid))
        wanted = (oid for _, _, kind, oid in rows if kind == "blob")
        blobs = (
            read_blob_objects(root, wanted)
            if blob_cache is None
            else read_blob_objects(root, wanted, cache=blob_cache)
        )
        entries = {
            path: SnapshotEntry(path, mode, blobs[oid] if kind == "blob" else b"")
            for path, mode, kind, oid in rows
        }
        return cls(root, commit, entries)

    @classmethod
    def from_index(cls, root: Path, *, paths: Iterable[str] | None = None) -> "GitSnapshot":
        """Load the Git index; with ``paths``, only those exact index entries."""

        pathspecs: list[str] = []
        if paths is not None:
            selected = sorted(set(paths))
            for path in selected:
                validate_repository_path(path)
            if not selected:
                return cls(root, "INDEX", {})
            pathspecs = ["--literal-pathspecs", "ls-files", "--stage", "-z", "--", *selected]
        else:
            pathspecs = ["ls-files", "--stage", "-z"]
        raw = run_git(root, *pathspecs)
        rows = []
        for item in raw.split(b"\0"):
            if not item:
                continue
            metadata, raw_path = item.split(b"\t", 1)
            mode, oid, stage = metadata.decode("ascii").split(" ")
            path = raw_path.decode("utf-8", "strict")
            if stage != "0":
                raise DomainError(f"unmerged index entry: {path}")
            rows.append((path, mode, oid))
        blob_modes = {"100644", "100755", "120000"}
        blobs = read_blob_objects(root, (oid for _, mode, oid in rows if mode in blob_modes))
        if run_git(root, *pathspecs) != raw:
            raise DomainError("Git index changed during snapshot acquisition")
        entries = {
            path: SnapshotEntry(path, mode, blobs[oid] if mode in blob_modes else b"")
            for path, mode, oid in rows
        }
        return cls(root, "INDEX", entries)

    @classmethod
    def from_worktree(cls, root: Path) -> "GitSnapshot":
        """Read the prospective Git worktree without a redundant path manifest."""

        paths = {
            item.decode("utf-8", "strict")
            for item in run_git(
                root,
                "ls-files",
                "--cached",
                "--others",
                "--exclude-standard",
                "-z",
            ).split(b"\0")
            if item
        }
        index_modes: dict[str, str] = {}
        for item in run_git(root, "ls-files", "--stage", "-z").split(b"\0"):
            if not item:
                continue
            metadata, raw_path = item.split(b"\t", 1)
            mode, _oid, stage = metadata.decode("ascii").split(" ")
            path = raw_path.decode("utf-8", "strict")
            if stage != "0":
                raise DomainError(f"unmerged index entry: {path}")
            index_modes[path] = mode
        entries: dict[str, SnapshotEntry] = {}
        for path in sorted(paths):
            validate_repository_path(path)
            full = root.joinpath(*PurePosixPath(path).parts)
            if not full.exists() and not full.is_symlink():
                continue
            if full.is_symlink():
                entries[path] = SnapshotEntry(
                    path,
                    "120000",
                    os.readlink(full).encode("utf-8"),
                    path in index_modes,
                )
            elif full.is_file():
                entries[path] = SnapshotEntry(
                    path,
                    index_modes.get(path, "100644"),
                    full.read_bytes(),
                    path in index_modes,
                )
            else:
                entries[path] = SnapshotEntry(path, "040000", b"", path in index_modes)
        return cls(root, "PROSPECTIVE_WORKTREE", entries)

    def get(self, path: str) -> SnapshotEntry | None:
        return self.entries.get(path)

    def artifact_sha256(self, path: str) -> str:
        entry = self.get(path)
        if entry is None:
            raise DomainError(f"missing exact-case Git path: {path}")
        if not entry.qualifies_as_evidence:
            raise DomainError(f"evidence is not a regular non-LFS blob: {path} ({entry.mode})")
        return hashlib.sha256(entry.data).hexdigest()


@dataclass(frozen=True)
class AuthorityMetadata:
    status: str
    supersedes: tuple[str, ...]
    superseded_by: tuple[str, ...]
    do_not_use: bool


def _restricted_yaml_load(text: str, label: str) -> Any:
    try:
        import yaml
    except ImportError as exc:
        raise DomainError("PyYAML is required for authority front matter") from exc

    class Loader(yaml.SafeLoader):
        pass

    def mapping(loader: Any, node: Any, deep: bool = False) -> dict[Any, Any]:
        result: dict[Any, Any] = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if not isinstance(key, str):
                raise DomainError(f"{label}: YAML mapping keys must be strings")
            if key == "<<":
                raise DomainError(f"{label}: YAML merge keys are prohibited")
            if key in result:
                raise DomainError(f"{label}: duplicate YAML key {key!r}")
            result[key] = loader.construct_object(value_node, deep=deep)
        return result

    Loader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
        mapping,
    )
    try:
        events = list(yaml.parse(text, Loader=Loader))
        for event in events:
            if isinstance(event, yaml.events.AliasEvent) or getattr(event, "anchor", None):
                raise DomainError(f"{label}: YAML aliases and anchors are prohibited")
            if getattr(event, "tag", None) is not None:
                raise DomainError(f"{label}: explicit YAML tags are prohibited")
        documents = list(yaml.load_all(text, Loader=Loader))
    except DomainError:
        raise
    except (TypeError, ValueError, yaml.YAMLError) as exc:
        raise DomainError(f"{label}: invalid restricted YAML: {exc}") from exc
    if len(documents) != 1:
        raise DomainError(f"{label}: exactly one YAML document is required")
    return documents[0]


def parse_authority_front_matter(data: bytes, path: str) -> AuthorityMetadata | None:
    if not data.startswith(b"---\n"):
        return None
    if b"\r" in data:
        raise DomainError(f"{path}: recognized authority artifact must be LF-only")
    try:
        text = data.decode("utf-8", "strict")
    except UnicodeDecodeError as exc:
        raise DomainError(f"{path}: invalid UTF-8 front matter") from exc
    lines = text.split("\n")
    closing = next((index for index in range(1, len(lines)) if lines[index] == "---"), None)
    if closing is None:
        raise DomainError(f"{path}: unterminated YAML front matter")
    if closing == len(lines) - 1:
        raise DomainError(f"{path}: YAML front-matter closing fence must be LF-terminated")
    front = "\n".join(lines[1:closing]) + "\n"
    return _authority_from_front_matter(front, path)


@functools.lru_cache(maxsize=65536)
def _authority_from_front_matter(front: str, path: str) -> AuthorityMetadata | None:
    """Recognize the authority quartet in one exact LF-terminated front-matter block.

    The result is a pure function of the block and the path, so it is memoized:
    the many snapshots that share an unchanged document parse its YAML once.
    Rejections raise and are never cached, so every call re-derives them.
    """

    front_lines = front.split("\n")[:-1]
    loaded = _restricted_yaml_load(front, path)
    if not isinstance(loaded, dict):
        raise DomainError(f"{path}: front matter must be one mapping")
    present = AUTHORITY_KEYS.intersection(loaded)
    if not present:
        return None
    if present != AUTHORITY_KEYS:
        # Legacy documents frequently use a generic ``status`` field (and, in
        # a few cases, other similarly named fields) for workflow state rather
        # than repository authority.  A partial quartet is therefore not
        # recognized machine-readable authority.  Failing closed here means
        # the artifact remains legacy/non-current evidence unless and until a
        # complete quartet is supplied; it is never promoted by inference.
        return None
    status = loaded["status"]
    supersedes = loaded["supersedes"]
    superseded_by = loaded["superseded_by"]
    veto = loaded["do_not_use_as_current_authority"]
    if not isinstance(status, str):
        raise DomainError(f"{path}: authority status must be a string")
    if status not in AUTHORITY_STATUSES:
        raise DomainError(
            f"{path}: invalid authority status; "
            f"expected one of {sorted(AUTHORITY_STATUSES)}"
        )
    if type(veto) is not bool:
        raise DomainError(f"{path}: authority veto must be a real boolean")
    bool_lines = [line for line in front_lines if line.startswith("do_not_use_as_current_authority:")]
    if len(bool_lines) != 1 or not re.fullmatch(
        r"do_not_use_as_current_authority: (?:true|false)", bool_lines[0]
    ):
        raise DomainError(f"{path}: authority boolean must use exact true/false spelling")
    for field, values in (("supersedes", supersedes), ("superseded_by", superseded_by)):
        if not isinstance(values, list) or any(not isinstance(item, str) for item in values):
            raise DomainError(f"{path}: {field} must be an array of strings")
        if len(values) != len(set(values)):
            raise DomainError(f"{path}: {field} contains duplicates")
        for target in values:
            validate_evidence_path(target)
    if status in {"canonical", "active_provisional"}:
        if veto or superseded_by:
            raise DomainError(f"{path}: current status contradicts veto/superseded_by")
    elif status == "superseded":
        if not veto or not superseded_by:
            raise DomainError(f"{path}: superseded requires veto=true and nonempty superseded_by")
    elif status == "historical_legacy" and not veto:
        raise DomainError(f"{path}: historical_legacy requires veto=true")
    elif status == "draft_noncurrent":
        if not veto or supersedes or superseded_by:
            raise DomainError(
                f"{path}: draft_noncurrent requires veto=true and empty supersession arrays"
            )
    return AuthorityMetadata(status, tuple(supersedes), tuple(superseded_by), veto)


class AuthorityGraph:
    def __init__(
        self,
        snapshot: GitSnapshot,
        *,
        front_matter_cache: MutableMapping[tuple[str, bytes], AuthorityMetadata | None] | None = None,
    ):
        """Build one snapshot's authority graph.

        ``front_matter_cache`` lets a caller that builds graphs for many
        snapshots sharing most documents parse each distinct document once.
        It maps the exact path and bytes to the accepted result; a rejected
        document is never stored, so every graph re-derives its error.
        """

        self.snapshot = snapshot
        self.metadata: dict[str, AuthorityMetadata | None] = {}
        self.edges: set[tuple[str, str]] = set()
        self.errors: list[str] = []
        self.invalid_paths: set[str] = set()
        self._front_matter_cache = front_matter_cache
        self._build()

    def _error(self, message: str, *paths: str) -> None:
        self.errors.append(message)
        self.invalid_paths.update(paths)

    def _build(self) -> None:
        markdown = sorted(
            path
            for path, entry in self.snapshot.entries.items()
            if path.startswith(("series/", "studies/"))
            and path.endswith(".md")
            and entry.mode == "100644"
            and entry.tracked
        )
        cache = self._front_matter_cache
        for path in markdown:
            data = self.snapshot.entries[path].data
            if cache is not None and (path, data) in cache:
                self.metadata[path] = cache[(path, data)]
                continue
            try:
                self.metadata[path] = parse_authority_front_matter(data, path)
            except DomainError as exc:
                self.metadata[path] = None
                self._error(str(exc), path)
                continue
            if cache is not None:
                cache[(path, data)] = self.metadata[path]
        for path, meta in self.metadata.items():
            if meta is None:
                continue
            for predecessor in meta.supersedes:
                self.edges.add((predecessor, path))
            for successor in meta.superseded_by:
                self.edges.add((path, successor))
        for predecessor, successor in sorted(self.edges):
            if predecessor == successor:
                self._error(f"self supersession edge: {predecessor}", predecessor)
                continue
            pred_entry = self.snapshot.get(predecessor)
            succ_entry = self.snapshot.get(successor)
            if pred_entry is None or pred_entry.mode != "100644" or not predecessor.endswith(".md"):
                self._error(f"dangling predecessor path: {predecessor}", predecessor, successor)
                continue
            if succ_entry is None or succ_entry.mode != "100644" or not successor.endswith(".md"):
                self._error(f"dangling successor path: {successor}", predecessor, successor)
                continue
            pred_meta = self.metadata.get(predecessor)
            succ_meta = self.metadata.get(successor)
            reciprocal = (
                pred_meta is not None
                and succ_meta is not None
                and successor in pred_meta.superseded_by
                and predecessor in succ_meta.supersedes
            )
            if not reciprocal:
                self._error(
                    f"nonreciprocal supersession edge: {predecessor} -> {successor}",
                    predecessor,
                    successor,
                )
        outgoing: dict[str, set[str]] = defaultdict(set)
        undirected: dict[str, set[str]] = defaultdict(set)
        for predecessor, successor in self.edges:
            outgoing[predecessor].add(successor)
            undirected[predecessor].add(successor)
            undirected[successor].add(predecessor)
        for path, meta in self.metadata.items():
            if meta and meta.status in {"canonical", "active_provisional"} and outgoing[path]:
                self._error(f"current authority has outgoing successor edge: {path}", path)
        visiting: set[str] = set()
        visited: set[str] = set()

        def visit(node: str) -> None:
            if node in visiting:
                self._error(f"supersession cycle includes {node}", node)
                return
            if node in visited:
                return
            visiting.add(node)
            for child in outgoing[node]:
                visit(child)
            visiting.remove(node)
            visited.add(node)

        for node in sorted(set(self.metadata) | set(outgoing)):
            visit(node)
        seen: set[str] = set()
        for seed in sorted(undirected):
            if seed in seen:
                continue
            component: set[str] = set()
            queue = deque([seed])
            while queue:
                node = queue.popleft()
                if node in component:
                    continue
                component.add(node)
                queue.extend(undirected[node])
            seen.update(component)
            contains_chain = any(
                self.metadata.get(node) is not None
                and self.metadata[node].status == "superseded"  # type: ignore[union-attr]
                for node in component
            )
            if contains_chain:
                sinks = [
                    node
                    for node in component
                    if self.metadata.get(node) is not None
                    and self.metadata[node].status in {"canonical", "active_provisional"}  # type: ignore[union-attr]
                    and not outgoing[node]
                ]
                if len(sinks) != 1:
                    self._error(
                        f"supersession component requires exactly one current sink; "
                        f"component={sorted(component)}, sinks={sorted(sinks)}",
                        *component,
                    )

    def classification(self, path: str) -> str:
        entry = self.snapshot.get(path)
        if entry is None or not entry.qualifies_as_evidence:
            return "MISSING"
        if path in self.invalid_paths:
            return "INVALID"
        meta = self.metadata.get(path)
        if meta is None:
            return "UNCLASSIFIED_LEGACY"
        outgoing = any(predecessor == path for predecessor, _ in self.edges)
        if meta.status == "canonical" and not outgoing:
            return "CANONICAL_CURRENT"
        if meta.status == "active_provisional" and not outgoing:
            return "ACTIVE_PROVISIONAL_CURRENT"
        if meta.status == "superseded":
            return "SUPERSEDED"
        if meta.status == "historical_legacy":
            return "HISTORICAL_LEGACY"
        if meta.status == "draft_noncurrent":
            return "DRAFT_NONCURRENT"
        return "INVALID"

    def current_eligible(self, path: str) -> bool:
        return self.classification(path) in {
            "CANONICAL_CURRENT",
            "ACTIVE_PROVISIONAL_CURRENT",
        }


def _alias_canonical(alias: Mapping[str, Any]) -> bytes:
    return json.dumps(
        dict(alias), ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def alias_sort_key(alias: Mapping[str, Any]) -> tuple[Any, ...]:
    return (
        str(alias.get("language", "")).encode("ascii", "strict"),
        str(alias.get("kind", "")).encode("ascii", "strict"),
        sort_key(str(alias.get("value", ""))),
        str(alias.get("value", "")).encode("utf-8"),
        _alias_canonical(alias),
    )


def _validate_aliases(record: Mapping[str, Any], label: str, errors: list[str]) -> None:
    scope_keys: dict[str, set[tuple[str, str, str]]] = {}
    for field in ("entity_aliases", "subject_aliases"):
        aliases = record.get(field, [])
        keys: set[tuple[str, str, str]] = set()
        for index, alias in enumerate(aliases):
            value = alias.get("value") if isinstance(alias, dict) else None
            language = alias.get("language") if isinstance(alias, dict) else None
            kind = alias.get("kind") if isinstance(alias, dict) else None
            note = alias.get("note") if isinstance(alias, dict) else None
            if not all(isinstance(item, str) for item in (value, language, kind)):
                errors.append(f"{label}.{field}[{index}]: malformed alias")
                continue
            try:
                require_nfc(value, f"{label}.{field}[{index}].value")
                if value != value.strip() or any(unicodedata.category(ch) == "Cc" for ch in value):
                    raise DomainError("alias has boundary whitespace or control characters")
                if language != language.lower() or not re.fullmatch(
                    r"[a-z]{2,8}(?:-[a-z0-9]{1,8})*", language
                ):
                    raise DomainError("language tag is not lower-case ASCII BCP47 form")
                if note is not None:
                    if not isinstance(note, str):
                        raise DomainError("alias note is not a string or null")
                    require_nfc(note, f"{label}.{field}[{index}].note")
                    if note != note.strip() or any(
                        unicodedata.category(char) == "Cc" for char in note
                    ):
                        raise DomainError(
                            "alias note has boundary whitespace or control characters"
                        )
                key = (fold(value), language, kind)
            except DomainError as exc:
                errors.append(f"{label}.{field}[{index}]: {exc}")
                continue
            if key in keys:
                errors.append(f"{label}.{field}: normalized duplicate alias {value!r}")
            keys.add(key)
        scope_keys[field] = keys
    overlap = scope_keys.get("entity_aliases", set()) & scope_keys.get("subject_aliases", set())
    if overlap:
        errors.append(f"{label}: normalized alias keys overlap entity and subject scopes")


def _series_ids(series_registry: Mapping[str, Any]) -> set[str]:
    raw = series_registry.get("series", [])
    if not isinstance(raw, list):
        return set()
    result: set[str] = set()
    for item in raw:
        if isinstance(item, dict) and isinstance(item.get("series_id"), str):
            result.add(item["series_id"])
    return result


def validate_discovery_records(
    records: Sequence[Mapping[str, Any]],
    series_registry: Mapping[str, Any],
    *,
    snapshot: GitSnapshot | None = None,
    authority: AuthorityGraph | None = None,
    labels: Sequence[str] | None = None,
) -> list[str]:
    """Validate the logical registry; ``labels`` names each record's source row."""

    errors: list[str] = []
    by_subject: dict[str, Mapping[str, Any]] = {}
    entity_fingerprints: dict[str, tuple[Any, ...]] = {}
    known_series = _series_ids(series_registry)
    if labels is not None and len(labels) != len(records):
        raise DomainError("discovery record labels must match the records one to one")
    for index, record in enumerate(records):
        label = labels[index] if labels is not None else f"record[{index}]"
        subject_id = record.get("analysis_subject_id")
        entity_id = record.get("character_entity_id")
        if isinstance(subject_id, str):
            if subject_id in by_subject:
                errors.append(f"{label}: duplicate analysis_subject_id {subject_id}")
            by_subject[subject_id] = record
        if not isinstance(subject_id, str) or not SUBJECT_ID_RE.fullmatch(subject_id):
            errors.append(f"{label}: invalid analysis_subject_id")
        if not isinstance(entity_id, str) or not ENTITY_ID_RE.fullmatch(entity_id):
            errors.append(f"{label}: invalid character_entity_id")
        elif isinstance(subject_id, str) and subject_id.split("@", 1)[0] != entity_id:
            errors.append(f"{label}: subject ID entity prefix differs from character_entity_id")
        series_id = record.get("series_id")
        franchise_id = record.get("franchise_id")
        namespace = franchise_id if franchise_id is not None else series_id
        if isinstance(entity_id, str) and isinstance(namespace, str):
            if entity_id.split(":", 1)[0] != namespace:
                errors.append(f"{label}: ID namespace must equal franchise_id or series_id")
        if isinstance(series_id, str) and series_id not in known_series:
            errors.append(f"{label}: unresolved series_id {series_id!r}")
        _validate_aliases(record, label, errors)
        if isinstance(entity_id, str):
            aliases = record.get("entity_aliases", [])
            try:
                canonical_aliases = tuple(
                    _alias_canonical(alias) for alias in sorted(aliases, key=alias_sort_key)
                )
            except (DomainError, TypeError, UnicodeError) as exc:
                errors.append(f"{label}: cannot canonicalize entity aliases: {exc}")
                canonical_aliases = ()
            fingerprint = (record.get("preferred_name"), franchise_id, canonical_aliases)
            previous = entity_fingerprints.get(entity_id)
            if previous is not None and previous != fingerprint:
                errors.append(f"{label}: entity-level drift for {entity_id}")
            entity_fingerprints[entity_id] = fingerprint
        dimensions = record.get("analytical_dimensions", [])
        if not isinstance(dimensions, list) or not dimensions or set(dimensions) - ANALYTICAL_DIMENSIONS:
            errors.append(f"{label}: invalid analytical_dimensions")
        evidence = record.get("evidence", [])
        evidence_by_id: dict[str, Mapping[str, Any]] = {}
        present: list[bool] = []
        for evidence_index, item in enumerate(evidence if isinstance(evidence, list) else []):
            item_label = f"{label}.evidence[{evidence_index}]"
            if not isinstance(item, dict):
                errors.append(f"{item_label}: evidence is not an object")
                continue
            evidence_id = item.get("evidence_id")
            if not isinstance(evidence_id, str) or not ID_RE.fullmatch(evidence_id):
                errors.append(f"{item_label}: invalid evidence_id")
            elif evidence_id in evidence_by_id:
                errors.append(f"{item_label}: duplicate evidence_id {evidence_id}")
            else:
                evidence_by_id[evidence_id] = item
            path = item.get("repository_path")
            try:
                if not isinstance(path, str):
                    raise DomainError("repository_path is not a string")
                validate_character_evidence_path(path)
            except DomainError as exc:
                errors.append(f"{item_label}: {exc}")
                path = None
            item_dimensions = item.get("dimensions", [])
            if isinstance(item_dimensions, list) and isinstance(dimensions, list):
                if not set(item_dimensions).issubset(set(dimensions)):
                    errors.append(f"{item_label}: evidence dimensions exceed record dimensions")
            anchor = item.get("anchor")
            if anchor is not None:
                try:
                    if not isinstance(anchor, str):
                        raise DomainError("anchor is not a string")
                    validate_anchor(anchor)
                except DomainError as exc:
                    errors.append(f"{item_label}: {exc}")
            if snapshot is not None and path is not None:
                entry = snapshot.get(path)
                qualifies = entry is not None and entry.qualifies_as_evidence
                present.append(qualifies)
        if snapshot is not None:
            if not present or not any(present):
                derived = "NOT_PRESENT"
            elif not all(present):
                errors.append(f"{label}: mixed present/absent evidence is migration-ledger-only")
                derived = None
            else:
                review_states = {item.get("review_state") for item in evidence}
                if not review_states.issubset({"UNREVIEWED", "REVIEWED"}):
                    errors.append(f"{label}: unknown evidence review_state")
                    derived = None
                elif "UNREVIEWED" in review_states:
                    derived = "PRESENT_UNREVIEWED"
                else:
                    derived = "PRESENT_REVIEWED"
            if derived is not None and record.get("materialization_status") != derived:
                errors.append(
                    f"{label}: materialization_status {record.get('materialization_status')!r} "
                    f"does not match derived {derived}"
                )
        coverage_ids: set[str] = set()
        for coverage_index, coverage in enumerate(record.get("analytical_coverage", [])):
            coverage_label = f"{label}.analytical_coverage[{coverage_index}]"
            coverage_id = coverage.get("coverage_id") if isinstance(coverage, dict) else None
            if not isinstance(coverage_id, str) or not ID_RE.fullmatch(coverage_id):
                errors.append(f"{coverage_label}: invalid coverage_id")
                continue
            if coverage_id in coverage_ids:
                errors.append(f"{coverage_label}: duplicate coverage_id")
            coverage_ids.add(coverage_id)
            evidence_ids = coverage.get("evidence_ids", [])
            if any(item not in evidence_by_id for item in evidence_ids):
                errors.append(f"{coverage_label}: unresolved evidence_ids")
            if record.get("curation_status") == "INCLUDED" and any(
                evidence_by_id[item].get("review_state") != "REVIEWED"
                for item in evidence_ids
                if item in evidence_by_id
            ):
                errors.append(f"{coverage_label}: included coverage references unreviewed evidence")
            if coverage.get("scope_type") == "RANGE" and coverage.get("unit") in {
                "EPISODE",
                "CHAPTER",
                "VOLUME",
                "STORY_CHAPTER",
            }:
                start = coverage.get("start")
                through = coverage.get("through")
                numeric_locator = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")
                if (
                    isinstance(start, str)
                    and isinstance(through, str)
                    and numeric_locator.fullmatch(start)
                    and numeric_locator.fullmatch(through)
                ):
                    start_key = tuple(int(part) for part in start.split("."))
                    through_key = tuple(int(part) for part in through.split("."))
                    if start_key > through_key:
                        errors.append(f"{coverage_label}: ordered range start exceeds through")
            if record.get("subject_kind") != "COMPOSITE_MODEL":
                if "component_subject_id" in coverage:
                    errors.append(f"{coverage_label}: component_subject_id is composite-only")
                if coverage.get("continuity_id") != record.get("continuity_id"):
                    errors.append(f"{coverage_label}: continuity differs from subject continuity")
        if record.get("curation_status") == "INCLUDED":
            if record.get("materialization_status") != "PRESENT_REVIEWED":
                errors.append(f"{label}: INCLUDED requires PRESENT_REVIEWED")
            if record.get("inclusion_basis") not in {"DEDICATED", "DISTRIBUTED_SUBSTANTIAL"}:
                errors.append(f"{label}: INCLUDED requires a qualifying inclusion_basis")
            if not evidence:
                errors.append(f"{label}: INCLUDED requires evidence")
            supported = {
                dimension
                for item in evidence
                if item.get("review_state") == "REVIEWED"
                for dimension in item.get("dimensions", [])
            }
            if isinstance(dimensions, list) and not set(dimensions).issubset(supported):
                errors.append(f"{label}: included dimensions lack reviewed evidence support")
            for item in evidence:
                if item.get("review_state") != "REVIEWED":
                    errors.append(f"{label}: INCLUDED contains unreviewed evidence")
                if authority is not None and not authority.current_eligible(item.get("repository_path", "")):
                    errors.append(
                        f"{label}: INCLUDED evidence is not current eligible: "
                        f"{item.get('repository_path')}"
                    )
        # Provisional display state is derived again by the generator from the
        # authority graph; it is intentionally never stored in the registry.

    leaf_cache: dict[str, set[str]] = {}
    stack: list[str] = []

    def leaves(subject_id: str) -> set[str]:
        if subject_id in leaf_cache:
            return leaf_cache[subject_id]
        if subject_id in stack:
            errors.append(f"composite dependency cycle: {' -> '.join(stack + [subject_id])}")
            return set()
        record = by_subject.get(subject_id)
        if record is None:
            errors.append(f"unresolved component subject: {subject_id}")
            return set()
        if record.get("subject_kind") != "COMPOSITE_MODEL":
            return {subject_id}
        stack.append(subject_id)
        combined: set[str] = set()
        branches: list[set[str]] = []
        for component in record.get("component_subject_ids", []):
            branch = leaves(component)
            if combined & branch:
                errors.append(f"{subject_id}: transitive component leaf occurs in multiple branches")
            combined.update(branch)
            branches.append(branch)
        stack.pop()
        if len(combined) < 2:
            errors.append(f"{subject_id}: composite must expand to at least two distinct leaves")
        leaf_cache[subject_id] = combined
        return combined

    for subject_id, record in by_subject.items():
        if record.get("subject_kind") != "COMPOSITE_MODEL":
            continue
        components = record.get("component_subject_ids", [])
        if len(components) != len(set(components)):
            errors.append(f"{subject_id}: duplicate component_subject_ids")
        for component_id in components:
            component = by_subject.get(component_id)
            if component_id == subject_id:
                errors.append(f"{subject_id}: composite may not reference itself")
            if component is not None:
                if component.get("character_entity_id") != record.get("character_entity_id"):
                    errors.append(f"{subject_id}: direct component entity mismatch at {component_id}")
                if component.get("series_id") != record.get("series_id"):
                    errors.append(f"{subject_id}: direct cross-series component is prohibited at {component_id}")
        leaf_ids = leaves(subject_id)
        continuities: set[str] = set()
        for leaf_id in leaf_ids:
            leaf = by_subject.get(leaf_id)
            if leaf is None:
                continue
            if leaf.get("character_entity_id") != record.get("character_entity_id"):
                errors.append(f"{subject_id}: component entity mismatch at {leaf_id}")
            if leaf.get("series_id") != record.get("series_id"):
                errors.append(f"{subject_id}: cross-series composite is prohibited at {leaf_id}")
            continuity = leaf.get("continuity_id")
            if isinstance(continuity, str):
                continuities.add(continuity)
        if not continuities:
            errors.append(f"{subject_id}: effective continuity scope is empty")
        for coverage in record.get("analytical_coverage", []):
            component = coverage.get("component_subject_id")
            if component not in leaf_ids:
                errors.append(f"{subject_id}: composite coverage must name a transitive leaf")
            elif coverage.get("continuity_id") != by_subject[component].get("continuity_id"):
                errors.append(f"{subject_id}: composite coverage continuity differs from leaf")
    return sorted(set(errors), key=lambda item: item.encode("utf-8"))


def resolve_evidence_entries(
    evidence_refs: Sequence[str],
    records: Sequence[Mapping[str, Any]],
    snapshot: GitSnapshot,
) -> list[dict[str, Any]]:
    by_subject: dict[str, Mapping[str, Any]] = {}
    for record_index, record in enumerate(records):
        subject_id = record.get("analysis_subject_id")
        if not isinstance(subject_id, str):
            raise DomainError(f"discovery record {record_index} has no valid analysis_subject_id")
        if subject_id in by_subject:
            raise DomainError(f"duplicate discovery analysis_subject_id: {subject_id}")
        seen_evidence: set[str] = set()
        evidence_items = record.get("evidence", [])
        if not isinstance(evidence_items, list):
            raise DomainError(f"{subject_id}: evidence is not an array")
        for evidence_index, item in enumerate(evidence_items):
            if not isinstance(item, Mapping):
                raise DomainError(f"{subject_id}: evidence[{evidence_index}] is not an object")
            evidence_id = item.get("evidence_id")
            if not isinstance(evidence_id, str):
                raise DomainError(f"{subject_id}: evidence[{evidence_index}] has no valid evidence_id")
            if evidence_id in seen_evidence:
                raise DomainError(f"{subject_id}: duplicate evidence_id: {evidence_id}")
            seen_evidence.add(evidence_id)
        by_subject[subject_id] = record
    if len(evidence_refs) != len(set(evidence_refs)):
        raise DomainError("duplicate top-level evidence_refs")
    if list(evidence_refs) != sorted(evidence_refs, key=evidence_ref_sort_key):
        raise DomainError("top-level evidence_refs are not in canonical order")
    entries: list[dict[str, Any]] = []
    for reference in evidence_refs:
        subject_id, evidence_id = parse_evidence_ref(reference)
        record = by_subject.get(subject_id)
        if record is None:
            raise DomainError(f"unresolved evidence subject: {subject_id}")
        evidence_by_id = {item["evidence_id"]: item for item in record.get("evidence", [])}
        evidence = evidence_by_id.get(evidence_id)
        if evidence is None:
            raise DomainError(f"unresolved evidence reference: {reference}")
        if evidence.get("review_state") != "REVIEWED":
            raise DomainError(f"evidence reference is not reviewed: {reference}")
        path = evidence["repository_path"]
        entries.append(
            {
                "analysis_subject_id": subject_id,
                "anchor": evidence.get("anchor"),
                "artifact_sha256": snapshot.artifact_sha256(path),
                "evidence_id": evidence_id,
                "repository_path": path,
            }
        )
    return entries


# The reconstruction capability registry is one logical registry stored as one
# JSONL file per analysis subject, grouped in one directory per ID namespace:
# characters/reconstruction_capabilities/<namespace>/<subject>.jsonl, where
# <subject> is the analysis_subject_id after its namespace. Records accumulate
# per subject (each reassessment keeps its predecessors), so a file grows only
# with one subject's own history, never with a franchise's subject count. The
# retired single file stays readable for historical commits and is rejected in
# current snapshots.
RECONSTRUCTION_REGISTRY_PREFIX = "characters/reconstruction_capabilities/"
LEGACY_RECONSTRUCTION_REGISTRY_PATH = "characters/reconstruction_capabilities.jsonl"
RECONSTRUCTION_INDEX_PATH = "characters/CHARACTER_RECONSTRUCTION_INDEX.md"
RECONSTRUCTION_INDEX_PAGE_PREFIX = "characters/reconstruction_index/"
RECONSTRUCTION_SCHEMA_PATH = (
    "governance/schemas/character-reconstruction-capability.schema.json"
)
RECONSTRUCTION_POLICY_PATH = (
    "governance/repository-controls/reconstruction-capability-policy.json"
)
RECONSTRUCTION_POLICY_SCHEMA = (
    "anime-manga-ln-games-analysis/reconstruction-capability-policy/v1"
)
RECONSTRUCTION_PUBLICATION_PHASES = frozenset({"CALIBRATION", "ROUTINE"})
# The storage layout the publication gate records. A further split of the
# registry amends it, which is the reviewed route for a change that touches
# the reconstruction outputs beside other paths.
RECONSTRUCTION_REGISTRY_LAYOUT = "SUBJECT_PARTITIONS_V1"
# The discovery registry is one logical registry stored as one JSONL partition
# per ID namespace: the franchise ID when set, otherwise the series ID. Every
# row of an entity, and every composite with its leaves, therefore shares one
# partition. The retired single file stays readable for historical commits,
# such as reconstruction basis commits, and is rejected in current snapshots.
DISCOVERY_REGISTRY_PREFIX = "characters/registry/"
LEGACY_DISCOVERY_REGISTRY_PATH = "characters/registry.jsonl"
CHARACTER_INDEX_PATH = "CHARACTER_ANALYSIS_INDEX.md"
CHARACTER_INDEX_PAGE_PREFIX = "characters/index/"
DISCOVERY_INPUT_PATHS = {
    "schema": "governance/schemas/character-analysis-index.schema.json",
    "series": "series/registry.json",
}
PARTITIONED_LAYOUT = "PARTITIONED"
LEGACY_LAYOUT = "LEGACY_SINGLE_FILE"
ABSENT_LAYOUT = "ABSENT"


def discovery_partition_path(namespace: str) -> str:
    return f"{DISCOVERY_REGISTRY_PREFIX}{namespace}.jsonl"


def character_index_page_path(namespace: str) -> str:
    return f"{CHARACTER_INDEX_PAGE_PREFIX}{namespace}.md"


def is_discovery_output(path: str) -> bool:
    """Whether a path is curated or generated by the discovery agent, in either layout."""

    return path in {CHARACTER_INDEX_PATH, LEGACY_DISCOVERY_REGISTRY_PATH} or path.startswith(
        (DISCOVERY_REGISTRY_PREFIX, CHARACTER_INDEX_PAGE_PREFIX)
    )


def record_namespace(record: Mapping[str, Any]) -> str | None:
    entity_id = record.get("character_entity_id")
    if isinstance(entity_id, str) and ENTITY_ID_RE.fullmatch(entity_id):
        return entity_id.split(":", 1)[0]
    return None


def _partition_namespace(path: str) -> str | None:
    if not path.startswith(DISCOVERY_REGISTRY_PREFIX) or not path.endswith(".jsonl"):
        return None
    namespace = path[len(DISCOVERY_REGISTRY_PREFIX) : -len(".jsonl")]
    return namespace if ID_RE.fullmatch(namespace) else None


@dataclass(frozen=True)
class DiscoveryRow:
    path: str
    line_number: int
    record: dict[str, Any]

    @property
    def label(self) -> str:
        return f"{self.path}:{self.line_number}"


@dataclass(frozen=True)
class DiscoveryRegistry:
    """One snapshot's logical discovery registry and its storage-layout violations."""

    layout: str
    rows: tuple[DiscoveryRow, ...]
    layout_errors: tuple[str, ...]

    @property
    def records(self) -> list[dict[str, Any]]:
        return [row.record for row in self.rows]

    @property
    def labels(self) -> list[str]:
        return [row.label for row in self.rows]


def read_discovery_registry(snapshot: GitSnapshot) -> DiscoveryRegistry:
    """Read the discovery registry of one snapshot in either storage layout.

    Undecodable bytes and coexisting layouts raise. Partition placement, row
    order and byte form are returned as layout errors for the caller to report.
    """

    legacy = snapshot.get(LEGACY_DISCOVERY_REGISTRY_PATH)
    partition_paths = sorted(
        (path for path in snapshot.entries if path.startswith(DISCOVERY_REGISTRY_PREFIX)),
        key=lambda item: item.encode("utf-8"),
    )
    if legacy is not None and partition_paths:
        raise DomainError(
            f"{snapshot.identity}: the retired {LEGACY_DISCOVERY_REGISTRY_PATH} and "
            f"{DISCOVERY_REGISTRY_PREFIX} partitions cannot coexist"
        )
    if legacy is not None:
        if legacy.mode != "100644" or not legacy.tracked:
            raise DomainError(
                f"{snapshot.identity}: {LEGACY_DISCOVERY_REGISTRY_PATH} is not a regular tracked blob"
            )
        rows = tuple(
            DiscoveryRow(LEGACY_DISCOVERY_REGISTRY_PATH, line_number, record)
            for line_number, record in decode_jsonl_with_lines(
                legacy.data, f"{snapshot.identity}:{LEGACY_DISCOVERY_REGISTRY_PATH}"
            )
        )
        return DiscoveryRegistry(LEGACY_LAYOUT, rows, ())
    if not partition_paths:
        return DiscoveryRegistry(ABSENT_LAYOUT, (), ())
    rows_list: list[DiscoveryRow] = []
    errors: list[str] = []
    for path in partition_paths:
        entry = snapshot.entries[path]
        namespace = _partition_namespace(path)
        if namespace is None or "/" in path[len(DISCOVERY_REGISTRY_PREFIX) :]:
            errors.append(
                f"unexpected path in the discovery registry: {path}; partitions are "
                f"{DISCOVERY_REGISTRY_PREFIX}<namespace>.jsonl"
            )
            continue
        if not entry.qualifies_as_evidence:
            errors.append(f"discovery partition is not a tracked regular blob: {path}")
            continue
        data = entry.data
        if not data:
            errors.append(f"discovery partition holds no rows: {path}; delete an emptied partition")
            continue
        if not data.endswith(b"\n") or data.startswith(b"\n") or b"\n\n" in data:
            errors.append(
                f"discovery partition must be one row per line with no blank lines and a final LF: {path}"
            )
        previous: bytes | None = None
        for line_number, record in decode_jsonl_with_lines(data, f"{snapshot.identity}:{path}"):
            row = DiscoveryRow(path, line_number, record)
            rows_list.append(row)
            owner = record_namespace(record)
            if owner is not None and owner != namespace:
                errors.append(
                    f"{row.label}: {record.get('analysis_subject_id')} belongs in "
                    f"{discovery_partition_path(owner)}"
                )
            subject_id = record.get("analysis_subject_id")
            if not isinstance(subject_id, str):
                continue
            current = subject_id.encode("utf-8")
            if previous is not None and current == previous:
                errors.append(f"{row.label}: duplicate analysis_subject_id {subject_id}")
            elif previous is not None and current < previous:
                errors.append(
                    f"{row.label}: rows must be in strictly ascending ASCII analysis_subject_id "
                    f"order; run tools/character_registry.py normalize"
                )
            previous = current
    return DiscoveryRegistry(PARTITIONED_LAYOUT, tuple(rows_list), tuple(errors))


def current_layout_errors(registry: DiscoveryRegistry) -> list[str]:
    """Storage errors for a current snapshot, which must use the partitioned layout."""

    if registry.layout == LEGACY_LAYOUT:
        return [
            f"{LEGACY_DISCOVERY_REGISTRY_PATH} is retired; store each row in "
            f"{DISCOVERY_REGISTRY_PREFIX}<namespace>.jsonl (run tools/character_registry.py normalize)"
        ]
    if registry.layout == ABSENT_LAYOUT:
        # Only a historical read treats absence as no rows; a current snapshot
        # that has lost every partition is missing an input, not empty.
        return [
            f"the discovery registry is absent: no {DISCOVERY_REGISTRY_PREFIX}<namespace>.jsonl "
            "partition is tracked"
        ]
    return list(registry.layout_errors)


def discovery_commit_snapshot(
    root: Path, commit: str, *, blob_cache: MutableMapping[str, bytes] | None = None
) -> GitSnapshot:
    """Load only the discovery registry of one commit, in either storage layout."""

    return GitSnapshot.from_commit(
        root,
        commit,
        paths={LEGACY_DISCOVERY_REGISTRY_PATH},
        prefixes={DISCOVERY_REGISTRY_PREFIX},
        blob_cache=blob_cache,
    )


def reconstruction_partition_path(subject_id: str) -> str:
    """The one file that holds every assessment of ``subject_id``."""

    if not SUBJECT_ID_RE.fullmatch(subject_id):
        raise DomainError(f"invalid analysis_subject_id: {subject_id!r}")
    namespace, subject = subject_id.split(":", 1)
    return f"{RECONSTRUCTION_REGISTRY_PREFIX}{namespace}/{subject}.jsonl"


def reconstruction_partition_subject(path: str) -> str | None:
    """The analysis_subject_id a partition path names, or None for a foreign path."""

    if not path.startswith(RECONSTRUCTION_REGISTRY_PREFIX) or not path.endswith(".jsonl"):
        return None
    remainder = path[len(RECONSTRUCTION_REGISTRY_PREFIX) : -len(".jsonl")]
    if remainder.count("/") != 1:
        return None
    namespace, subject = remainder.split("/")
    subject_id = f"{namespace}:{subject}"
    return subject_id if SUBJECT_ID_RE.fullmatch(subject_id) else None


def reconstruction_index_page_path(namespace: str) -> str:
    return f"{RECONSTRUCTION_INDEX_PAGE_PREFIX}{namespace}.md"


def is_reconstruction_output(path: str) -> bool:
    """Whether a path is written by the reconstruction evaluator, in either layout."""

    return path in {RECONSTRUCTION_INDEX_PATH, LEGACY_RECONSTRUCTION_REGISTRY_PATH} or path.startswith(
        (RECONSTRUCTION_REGISTRY_PREFIX, RECONSTRUCTION_INDEX_PAGE_PREFIX)
    )


@dataclass(frozen=True)
class ReconstructionRow:
    path: str
    line_number: int
    record: dict[str, Any]

    @property
    def label(self) -> str:
        return f"{self.path}:{self.line_number}"


@dataclass(frozen=True)
class ReconstructionRegistry:
    """One snapshot's logical capability registry and its storage-layout violations.

    ``rows`` is in ASCII ``assessment_id`` order over the whole registry, the
    order the retired single file kept, so consumers see one registry whichever
    layout stores it.
    """

    layout: str
    rows: tuple[ReconstructionRow, ...]
    layout_errors: tuple[str, ...]

    @property
    def records(self) -> list[dict[str, Any]]:
        return [row.record for row in self.rows]


def _assessment_order(row: ReconstructionRow) -> tuple[int, bytes]:
    identifier = row.record.get("assessment_id")
    if isinstance(identifier, str):
        return (0, identifier.encode("utf-8"))
    return (1, f"{row.path}:{row.line_number}".encode("utf-8"))


def read_reconstruction_registry(snapshot: GitSnapshot) -> ReconstructionRegistry:
    """Read the capability registry of one snapshot in either storage layout.

    Undecodable bytes and coexisting layouts raise. Partition placement, row
    order, byte form and cross-file assessment_id uniqueness are returned as
    layout errors for the caller to report.
    """

    legacy = snapshot.get(LEGACY_RECONSTRUCTION_REGISTRY_PATH)
    partition_paths = sorted(
        (path for path in snapshot.entries if path.startswith(RECONSTRUCTION_REGISTRY_PREFIX)),
        key=lambda item: item.encode("utf-8"),
    )
    if legacy is not None and partition_paths:
        raise DomainError(
            f"{snapshot.identity}: the retired {LEGACY_RECONSTRUCTION_REGISTRY_PATH} and "
            f"{RECONSTRUCTION_REGISTRY_PREFIX} partitions cannot coexist"
        )
    if legacy is not None:
        if not legacy.qualifies_as_evidence:
            raise DomainError(
                f"{snapshot.identity}: {LEGACY_RECONSTRUCTION_REGISTRY_PATH} is not a regular tracked blob"
            )
        rows = tuple(
            ReconstructionRow(LEGACY_RECONSTRUCTION_REGISTRY_PATH, line_number, record)
            for line_number, record in decode_reconstruction_registry(
                legacy.data, f"{snapshot.identity}:{LEGACY_RECONSTRUCTION_REGISTRY_PATH}"
            )
        )
        return ReconstructionRegistry(LEGACY_LAYOUT, rows, ())
    if not partition_paths:
        return ReconstructionRegistry(ABSENT_LAYOUT, (), ())
    rows_list: list[ReconstructionRow] = []
    errors: list[str] = []
    seen: dict[str, str] = {}
    for path in partition_paths:
        entry = snapshot.entries[path]
        subject_id = reconstruction_partition_subject(path)
        if subject_id is None:
            errors.append(
                f"unexpected path in the capability registry: {path}; partitions are "
                f"{RECONSTRUCTION_REGISTRY_PREFIX}<namespace>/<subject>.jsonl"
            )
            continue
        if not entry.qualifies_as_evidence:
            errors.append(f"capability partition is not a tracked regular blob: {path}")
            continue
        data = entry.data
        if not data:
            errors.append(f"capability partition holds no records: {path}; delete an emptied partition")
            continue
        try:
            decoded = decode_reconstruction_registry(data, f"{snapshot.identity}:{path}")
        except DomainError as exc:
            errors.append(str(exc))
            continue
        for line_number, record in decoded:
            row = ReconstructionRow(path, line_number, record)
            rows_list.append(row)
            owner = record.get("analysis_subject_id")
            if isinstance(owner, str) and SUBJECT_ID_RE.fullmatch(owner) and owner != subject_id:
                errors.append(f"{row.label}: {owner} belongs in {reconstruction_partition_path(owner)}")
            identifier = record.get("assessment_id")
            if not isinstance(identifier, str):
                continue
            if identifier in seen:
                errors.append(
                    f"{row.label}: duplicate assessment_id {identifier}; also in {seen[identifier]}"
                )
            else:
                seen[identifier] = row.label
    rows_list.sort(key=_assessment_order)
    return ReconstructionRegistry(PARTITIONED_LAYOUT, tuple(rows_list), tuple(errors))


def current_reconstruction_layout_errors(registry: ReconstructionRegistry) -> list[str]:
    """Storage errors for a current snapshot, which must use the partitioned layout."""

    if registry.layout == LEGACY_LAYOUT:
        return [
            f"{LEGACY_RECONSTRUCTION_REGISTRY_PATH} is retired; store each record in "
            f"{RECONSTRUCTION_REGISTRY_PREFIX}<namespace>/<subject>.jsonl "
            "(run tools/reconstruction_registry.py normalize)"
        ]
    if registry.layout == ABSENT_LAYOUT:
        # The registry has held records since 2026-10-23; a current snapshot
        # without any partition is missing an input, not empty.
        return [
            f"the capability registry is absent: no {RECONSTRUCTION_REGISTRY_PREFIX}"
            "<namespace>/<subject>.jsonl partition is tracked"
        ]
    return list(registry.layout_errors)


def reconstruction_commit_snapshot(
    root: Path, commit: str, *, blob_cache: MutableMapping[str, bytes] | None = None
) -> GitSnapshot:
    """Load only the capability registry of one commit, in either storage layout."""

    return GitSnapshot.from_commit(
        root,
        commit,
        paths={LEGACY_RECONSTRUCTION_REGISTRY_PATH},
        prefixes={RECONSTRUCTION_REGISTRY_PREFIX},
        blob_cache=blob_cache,
    )


HISTORICAL_ASSESSMENT_STATUSES = frozenset({"STALE", "SUPERSEDED"})
CURRENT_CLAIM_STATUSES = frozenset({"CANDIDATE", "REVIEWED"})
# Published claims are immutable. Only the lifecycle fields below may change,
# and only along these edges; any other revision is a new superseding record.
ASSESSMENT_TRANSITIONS = {
    "UNASSESSED": frozenset(),
    "CANDIDATE": frozenset({"REVIEWED", "STALE", "SUPERSEDED"}),
    "REVIEWED": frozenset({"STALE", "SUPERSEDED"}),
    "STALE": frozenset({"SUPERSEDED"}),
    "SUPERSEDED": frozenset(),
}
ASSESSMENT_LIFECYCLE_FIELDS = frozenset(
    {"assessment_status", "stale_reason", "superseded_by_assessment_id"}
)
# Derived, never stored: the present applicability of a recorded assessment.
EFFECTIVE_CURRENT_STATES = frozenset({"CURRENT_REVIEWED", "CURRENT_PROVISIONAL"})


def load_discovery_snapshot_records(
    selected: GitSnapshot, *, authority: AuthorityGraph | None = None
) -> list[dict[str, Any]]:
    """Return the fully validated discovery registry of one exact snapshot.

    Either storage layout is accepted, so basis commits from before the
    partition migration stay reproducible. ``authority`` is the graph of
    ``selected`` when the caller has already built it.
    """

    entries = {name: selected.get(path) for name, path in DISCOVERY_INPUT_PATHS.items()}
    invalid = [
        path
        for name, path in DISCOVERY_INPUT_PATHS.items()
        if entries[name] is None
        or entries[name].mode != "100644"
        or not entries[name].tracked
    ]
    registry = read_discovery_registry(selected)
    if registry.layout == ABSENT_LAYOUT:
        invalid.append(DISCOVERY_REGISTRY_PREFIX)
    if invalid:
        raise DomainError(
            f"{selected.identity}: basis discovery inputs are unavailable as regular tracked blobs: {invalid}"
        )
    records_at_snapshot = registry.records
    schema = decode_json(
        entries["schema"].data,  # type: ignore[union-attr]
        f"{selected.identity}:character-analysis-index.schema.json",
    )
    series_registry = decode_json(
        entries["series"].data,  # type: ignore[union-attr]
        f"{selected.identity}:series/registry.json",
    )
    if not isinstance(schema, dict) or not isinstance(series_registry, dict):
        raise DomainError(f"{selected.identity}: invalid basis discovery schema/series registry")
    validate_schema_document(schema, f"{selected.identity}: discovery schema")
    diagnostics: list[SchemaDiagnostic] = []
    for row in registry.rows:
        diagnostics.extend(
            schema_diagnostics(row.record, schema, row.path, line_number=row.line_number)
        )
    failures = render_schema_diagnostics(diagnostics)
    if failures:
        raise DomainError(
            f"{selected.identity}: invalid basis discovery registry schema: "
            + " | ".join(failures)
        )
    basis_authority = authority if authority is not None else AuthorityGraph(selected)
    failures.extend(registry.layout_errors)
    failures.extend(basis_authority.errors)
    failures.extend(
        validate_discovery_records(
            records_at_snapshot,
            series_registry,
            snapshot=selected,
            authority=basis_authority,
            labels=registry.labels,
        )
    )
    if failures:
        raise DomainError(
            f"{selected.identity}: invalid basis discovery registry: "
            + " | ".join(sorted(set(failures), key=lambda item: item.encode("utf-8")))
        )
    return records_at_snapshot


@dataclass(frozen=True)
class AssessmentCurrentness:
    """Derived present applicability of one recorded assessment.

    The recorded ``assessment_status`` is historical publication state. This
    object is computed against a comparison snapshot and is never stored.
    """

    assessment_id: str
    analysis_subject_id: str
    recorded_status: str
    effective_state: str
    reasons: tuple[str, ...]

    @property
    def effectively_current(self) -> bool:
        return self.effective_state in EFFECTIVE_CURRENT_STATES

    def as_json(self) -> dict[str, Any]:
        return {
            "analysis_subject_id": self.analysis_subject_id,
            "assessment_id": self.assessment_id,
            "effective_state": self.effective_state,
            "reasons": list(self.reasons),
            "recorded_status": self.recorded_status,
        }


@dataclass
class ReconstructionEvaluation:
    errors: list[str]
    # Indexed by registry position; populated only for records whose basis resolved.
    basis_entries: dict[int, tuple[dict[str, Any], ...]]
    basis_records: dict[int, Mapping[str, Any]]
    # Indexed by registry position; populated only when a comparison is supplied.
    currentness: dict[int, AssessmentCurrentness]


def subject_scope_projection(record: Mapping[str, Any]) -> tuple[Any, ...]:
    components = record.get("component_subject_ids") or []
    return (
        record.get("character_entity_id"),
        record.get("series_id"),
        record.get("franchise_id"),
        record.get("subject_kind"),
        record.get("continuity_id"),
        record.get("incarnation_id"),
        record.get("state_id"),
        tuple(sorted(str(item) for item in components)),
    )


def reviewed_evidence_membership(record: Mapping[str, Any]) -> frozenset[tuple[Any, ...]]:
    return frozenset(
        (item.get("evidence_id"), item.get("repository_path"), item.get("anchor"))
        for item in record.get("evidence", [])
        if isinstance(item, Mapping) and item.get("review_state") == "REVIEWED"
    )


def coverage_projection(record: Mapping[str, Any]) -> bytes:
    coverage = [item for item in record.get("analytical_coverage", []) if isinstance(item, Mapping)]
    coverage.sort(key=lambda item: str(item.get("coverage_id", "")).encode("utf-8"))
    return json.dumps(coverage, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(
        "utf-8"
    )


def assessment_currentness_reasons(
    basis_record: Mapping[str, Any],
    basis_entries: Sequence[Mapping[str, Any]],
    comparison: GitSnapshot,
    comparison_record: Mapping[str, Any] | None,
    comparison_authority: AuthorityGraph,
) -> tuple[str, ...]:
    """Material differences between an assessment basis and a comparison snapshot.

    Only the assessed subject's discovery row and the exact referenced evidence
    are consulted, so unrelated repository changes never cause staleness.
    """

    if comparison_record is None:
        return ("SUBJECT_ABSENT",)
    reasons: set[str] = set()
    if subject_scope_projection(comparison_record) != subject_scope_projection(basis_record):
        reasons.add("SUBJECT_SCOPE_CHANGED")
    if comparison_record.get("curation_status") != basis_record.get("curation_status"):
        reasons.add("SUBJECT_CURATION_CHANGED")
    if comparison_record.get("curation_status") != "INCLUDED":
        reasons.add("SUBJECT_NOT_INCLUDED")
    if coverage_projection(comparison_record) != coverage_projection(basis_record):
        reasons.add("SUBJECT_COVERAGE_CHANGED")
    if reviewed_evidence_membership(comparison_record) != reviewed_evidence_membership(
        basis_record
    ):
        reasons.add("EVIDENCE_MEMBERSHIP_CHANGED")
    current_evidence = {
        item.get("evidence_id"): item
        for item in comparison_record.get("evidence", [])
        if isinstance(item, Mapping)
    }
    comparison_entries: list[dict[str, Any]] = []
    for entry in basis_entries:
        item = current_evidence.get(entry["evidence_id"])
        if item is None or item.get("review_state") != "REVIEWED":
            reasons.add("EVIDENCE_UNRESOLVED")
            continue
        path = item.get("repository_path")
        anchor = item.get("anchor")
        if path != entry["repository_path"] or anchor != entry["anchor"]:
            reasons.add("EVIDENCE_LOCATION_CHANGED")
            continue
        target = comparison.get(path)
        if target is None or not target.qualifies_as_evidence:
            reasons.add("EVIDENCE_TARGET_MISSING")
            continue
        artifact_hash = hashlib.sha256(target.data).hexdigest()
        if artifact_hash != entry["artifact_sha256"]:
            reasons.add("EVIDENCE_BYTES_CHANGED")
        if not comparison_authority.current_eligible(path):
            reasons.add("EVIDENCE_AUTHORITY_NONCURRENT")
        comparison_entries.append({**entry, "artifact_sha256": artifact_hash})
    if not reasons:
        # Defense in depth: the frozen digest must also agree at the comparison.
        try:
            if evidence_set_digest(comparison_entries)[0] != evidence_set_digest(basis_entries)[0]:
                reasons.add("EVIDENCE_SET_DIGEST_CHANGED")
        except DomainError:
            reasons.add("EVIDENCE_SET_DIGEST_CHANGED")
    return tuple(sorted(reasons))


def _effective_state(recorded_status: Any, reasons: Sequence[str]) -> str:
    if recorded_status == "STALE":
        return "RECORDED_STALE"
    if recorded_status == "SUPERSEDED":
        return "RECORDED_SUPERSEDED"
    if recorded_status == "UNASSESSED":
        return "RECORDED_UNASSESSED"
    if reasons:
        return "EFFECTIVELY_STALE"
    return "CURRENT_REVIEWED" if recorded_status == "REVIEWED" else "CURRENT_PROVISIONAL"


def is_ancestor_commit(repository: Path, ancestor: str, descendant: str) -> bool:
    if not FULL_COMMIT_RE.fullmatch(ancestor) or not FULL_COMMIT_RE.fullmatch(descendant):
        raise DomainError("ancestry checks require full lower-case commit object IDs")
    completed = subprocess.run(
        [*local_git(repository), "merge-base", "--is-ancestor", ancestor, descendant],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if completed.returncode == 0:
        return True
    if completed.returncode == 1:
        return False
    detail = completed.stderr.decode("utf-8", "replace").strip()
    raise DomainError(f"unable to verify basis commit ancestry: {detail}")


def evaluate_reconstruction_assessments(
    assessments: Sequence[Mapping[str, Any]],
    repository: Path,
    *,
    comparison: GitSnapshot | None = None,
    comparison_records: Sequence[Mapping[str, Any]] | None = None,
    comparison_authority: AuthorityGraph | None = None,
    basis_ancestor_of: str | None = None,
) -> ReconstructionEvaluation:
    """Separate historical validity from derived effective currentness.

    ``errors`` covers facts that must hold at each assessment's own basis
    commit: record-local claim structure, exact claim unions, basis discovery
    binding and scope, raw artifact hashes, the evidence-set digest, basis
    authority, reciprocal supersession and, when requested, basis ancestry.
    Those facts never change after publication, so a historically valid
    assessment remains reproducible.

    When ``comparison`` is supplied, ``currentness`` records whether each
    CANDIDATE or REVIEWED assessment still applies to that snapshot. A stale
    result is not an error here: callers decide whether it blocks a change.
    """

    errors: list[str] = []
    basis_entries: dict[int, tuple[dict[str, Any], ...]] = {}
    basis_records: dict[int, Mapping[str, Any]] = {}
    currentness: dict[int, AssessmentCurrentness] = {}
    by_assessment: dict[str, Mapping[str, Any]] = {}
    snapshot_cache: dict[str, GitSnapshot] = {}
    basis_record_cache: dict[str, list[dict[str, Any]]] = {}
    basis_authority_cache: dict[str, AuthorityGraph] = {}
    ancestry_cache: dict[str, bool] = {}
    # Basis commits share nearly every blob; verified bytes are read once per
    # evaluation and shared by object ID instead of once per basis commit.
    blob_cache: dict[str, bytes] = {}
    # Likewise nearly every document: each distinct one is parsed once, and
    # one graph per basis commit serves both its registry and its assessments.
    front_matter_cache: dict[tuple[str, bytes], AuthorityMetadata | None] = {}

    def snapshot(commit: str) -> GitSnapshot:
        if commit not in snapshot_cache:
            snapshot_cache[commit] = GitSnapshot.from_commit(
                repository, commit, blob_cache=blob_cache
            )
        return snapshot_cache[commit]

    def records_at(commit: str) -> list[dict[str, Any]]:
        if commit not in basis_record_cache:
            basis_record_cache[commit] = load_discovery_snapshot_records(
                snapshot(commit), authority=authority_at(commit)
            )
        return basis_record_cache[commit]

    def authority_at(commit: str) -> AuthorityGraph:
        if commit not in basis_authority_cache:
            basis_authority_cache[commit] = AuthorityGraph(
                snapshot(commit), front_matter_cache=front_matter_cache
            )
        return basis_authority_cache[commit]

    comparison_by_subject: dict[str, Mapping[str, Any]] | None = None
    comparison_failure: str | None = None
    if comparison is not None and assessments:
        try:
            if comparison_records is None:
                comparison_records = load_discovery_snapshot_records(comparison)
            comparison_by_subject = {}
            for record in comparison_records:
                subject = record.get("analysis_subject_id")
                if isinstance(subject, str):
                    comparison_by_subject[subject] = record
            if comparison_authority is None:
                comparison_authority = AuthorityGraph(comparison)
        except DomainError as exc:
            comparison_failure = str(exc)

    for index, assessment in enumerate(assessments):
        label = f"assessment[{index}]"
        assessment_id = assessment.get("assessment_id")
        if isinstance(assessment_id, str):
            if assessment_id in by_assessment:
                errors.append(f"{label}: duplicate assessment_id {assessment_id}")
            by_assessment[assessment_id] = assessment
        subject_id = assessment.get("analysis_subject_id")
        status = assessment.get("assessment_status")
        scope = assessment.get("assessment_scope", {})
        if not isinstance(scope, dict):
            errors.append(f"{label}: assessment_scope is not an object")
            continue

        claimed: set[str] = set()
        dimensions = assessment.get("dimensions", [])
        dimension_names = [
            item.get("dimension") for item in dimensions if isinstance(item, dict)
        ] if isinstance(dimensions, list) else []
        if Counter(dimension_names) != Counter({item: 1 for item in RECONSTRUCTION_DIMENSIONS}):
            errors.append(f"{label}: dimensions must contain every controlled dimension exactly once")
        scenarios = assessment.get("scenario_readiness", [])
        scenario_names = [
            item.get("scenario") for item in scenarios if isinstance(item, dict)
        ] if isinstance(scenarios, list) else []
        if Counter(scenario_names) != Counter({item: 1 for item in SCENARIO_CATEGORIES}):
            errors.append(f"{label}: scenario_readiness must contain every category exactly once")
        for field in ("dimensions", "scenario_readiness"):
            values = assessment.get(field, [])
            if isinstance(values, list):
                for claim in values:
                    if isinstance(claim, dict):
                        for reference in claim.get("evidence_refs", []):
                            if isinstance(reference, str):
                                claimed.add(reference)
        limits = assessment.get("known_limits", [])
        if isinstance(limits, list):
            limit_ids = [
                item.get("limit_id") for item in limits if isinstance(item, dict)
            ]
            if len(limit_ids) != len(set(limit_ids)):
                errors.append(f"{label}: duplicate known-limit limit_id")
            for limit in limits:
                if not isinstance(limit, dict):
                    continue
                references = limit.get("evidence_refs", [])
                if limit.get("support_kind") == "EVIDENCE_GAP" and references:
                    errors.append(f"{label}: EVIDENCE_GAP known limit must have no evidence_refs")
                if limit.get("support_kind") == "EVIDENCE_BACKED" and not references:
                    errors.append(f"{label}: EVIDENCE_BACKED known limit requires evidence_refs")
                if limit.get("support_kind") == "EVIDENCE_BACKED":
                    for reference in references:
                        if isinstance(reference, str):
                            claimed.add(reference)
        top_refs = assessment.get("evidence_refs", [])
        if not isinstance(top_refs, list):
            errors.append(f"{label}: top-level evidence_refs is not an array")
            continue
        try:
            canonical_claimed = sorted(claimed, key=evidence_ref_sort_key)
            for reference in top_refs:
                parsed_subject, _ = parse_evidence_ref(reference)
                if parsed_subject != subject_id:
                    errors.append(f"{label}: evidence reference belongs to another subject: {reference}")
            if top_refs != canonical_claimed:
                errors.append(
                    f"{label}: top-level evidence_refs must equal the canonical exact union of claim refs"
                )
        except DomainError as exc:
            errors.append(f"{label}: {exc}")
            continue
        if status in CURRENT_CLAIM_STATUSES and not top_refs:
            errors.append(f"{label}: {status} requires a nonempty evidence union")
        if status == "UNASSESSED" and top_refs:
            errors.append(f"{label}: UNASSESSED requires an empty evidence union")
        basis_commit = scope.get("basis_commit")
        if not isinstance(basis_commit, str):
            errors.append(f"{label}: basis_commit is missing")
            continue
        try:
            basis = snapshot(basis_commit)
            if basis_ancestor_of is not None:
                if basis_commit not in ancestry_cache:
                    ancestry_cache[basis_commit] = is_ancestor_commit(
                        repository, basis_commit, basis_ancestor_of
                    )
                if not ancestry_cache[basis_commit]:
                    raise DomainError(
                        f"basis_commit {basis_commit} is not an ancestor of the integrated "
                        f"history {basis_ancestor_of}"
                    )
            basis_by_subject = {
                item["analysis_subject_id"]: item for item in records_at(basis_commit)
            }
            basis_record = basis_by_subject.get(subject_id)
            if basis_record is None:
                raise DomainError(
                    f"basis discovery registry does not contain subject {subject_id}"
                )
            if assessment.get("character_entity_id") != basis_record.get("character_entity_id"):
                errors.append(f"{label}: character_entity_id differs from basis discovery record")
            if status in CURRENT_CLAIM_STATUSES and basis_record.get("curation_status") != "INCLUDED":
                errors.append(f"{label}: {status} requires an INCLUDED basis discovery subject")
            for field in ("continuity_id", "incarnation_id", "state_id"):
                if scope.get(field) != basis_record.get(field):
                    errors.append(
                        f"{label}: assessment_scope.{field} differs from basis discovery record"
                    )
            if basis_record.get("subject_kind") == "COMPOSITE_MODEL":
                if sorted(scope.get("component_subject_ids", [])) != sorted(
                    basis_record.get("component_subject_ids", [])
                ):
                    errors.append(
                        f"{label}: composite scope differs from basis discovery component set"
                    )
            elif "component_subject_ids" in scope:
                errors.append(
                    f"{label}: non-composite basis subject cannot have component_subject_ids"
                )
            entries = resolve_evidence_entries(top_refs, records_at(basis_commit), basis)
            digest, _serialized = evidence_set_digest(entries)
            if scope.get("evidence_set_algorithm") != EVIDENCE_SET_ALGORITHM:
                errors.append(f"{label}: invalid evidence_set_algorithm")
            if scope.get("evidence_set_sha256") != digest:
                errors.append(
                    f"{label}: evidence_set_sha256 mismatch; declared="
                    f"{scope.get('evidence_set_sha256')}, derived={digest}"
                )
            basis_authority = authority_at(basis_commit)
            errors.extend(f"{label}: basis authority: {item}" for item in basis_authority.errors)
            if status == "REVIEWED":
                for reference, entry in zip(top_refs, entries):
                    if not basis_authority.current_eligible(entry["repository_path"]):
                        errors.append(
                            f"{label}: REVIEWED basis evidence is not current eligible: {reference}"
                        )
            basis_entries[index] = tuple(entries)
            basis_records[index] = basis_record
        except DomainError as exc:
            errors.append(f"{label}: {exc}")

        if comparison is not None and isinstance(assessment_id, str) and isinstance(subject_id, str):
            if status in CURRENT_CLAIM_STATUSES:
                if comparison_failure is not None:
                    reasons: tuple[str, ...] = ("COMPARISON_UNAVAILABLE",)
                elif index not in basis_entries:
                    reasons = ("BASIS_UNVERIFIED",)
                else:
                    reasons = assessment_currentness_reasons(
                        basis_records[index],
                        basis_entries[index],
                        comparison,
                        comparison_by_subject.get(subject_id),  # type: ignore[union-attr]
                        comparison_authority,  # type: ignore[arg-type]
                    )
            else:
                reasons = ()
            currentness[index] = AssessmentCurrentness(
                assessment_id=assessment_id,
                analysis_subject_id=subject_id,
                recorded_status=str(status),
                effective_state=_effective_state(status, reasons),
                reasons=reasons,
            )

    outgoing: dict[str, str] = {}

    def compatibility_key(assessment: Mapping[str, Any]) -> tuple[Any, ...]:
        scope = assessment.get("assessment_scope")
        if not isinstance(scope, Mapping):
            return (None, None, None, None)
        components = scope.get("component_subject_ids", [])
        if not isinstance(components, list) or not all(isinstance(item, str) for item in components):
            canonical_components: tuple[str, ...] | None = None
        else:
            canonical_components = tuple(sorted(components, key=lambda item: item.encode("ascii")))
        return (
            scope.get("continuity_id"),
            scope.get("incarnation_id"),
            scope.get("state_id"),
            canonical_components,
        )

    for assessment_id, assessment in by_assessment.items():
        predecessor = assessment.get("supersedes_assessment_id")
        successor = assessment.get("superseded_by_assessment_id")
        if isinstance(predecessor, str):
            other = by_assessment.get(predecessor)
            if other is None or other.get("superseded_by_assessment_id") != assessment_id:
                errors.append(f"assessment supersession is unresolved/nonreciprocal: {predecessor} -> {assessment_id}")
            else:
                outgoing[predecessor] = assessment_id
                if other.get("character_entity_id") != assessment.get("character_entity_id"):
                    errors.append(f"assessment supersession crosses entities: {predecessor} -> {assessment_id}")
                if other.get("analysis_subject_id") != assessment.get("analysis_subject_id"):
                    errors.append(f"assessment supersession crosses subjects: {predecessor} -> {assessment_id}")
                if compatibility_key(other) != compatibility_key(assessment):
                    errors.append(
                        f"assessment supersession has incompatible subject scope: "
                        f"{predecessor} -> {assessment_id}"
                    )
        if isinstance(successor, str):
            other = by_assessment.get(successor)
            if other is None or other.get("supersedes_assessment_id") != assessment_id:
                errors.append(f"assessment supersession is unresolved/nonreciprocal: {assessment_id} -> {successor}")
            else:
                outgoing[assessment_id] = successor
    for seed in outgoing:
        seen: set[str] = set()
        node = seed
        while node in outgoing:
            if node in seen:
                errors.append(f"assessment supersession cycle includes {node}")
                break
            seen.add(node)
            node = outgoing[node]
    return ReconstructionEvaluation(
        errors=sorted(set(errors), key=lambda item: item.encode("utf-8")),
        basis_entries=basis_entries,
        basis_records=basis_records,
        currentness=currentness,
    )


def validate_reconstruction_assessments(
    assessments: Sequence[Mapping[str, Any]],
    records: Sequence[Mapping[str, Any]],
    repository: Path,
    *,
    comparison_commit: str | None = None,
) -> list[str]:
    """Strict certification: historical validity plus present currentness.

    ``records`` is the comparison discovery registry. Every CANDIDATE or
    REVIEWED record must agree with it, and when ``comparison_commit`` is
    supplied a REVIEWED record that is no longer effectively current fails.
    This is the gate for newly published or promoted claims; repository-wide
    validation of untouched historical records uses
    ``evaluate_reconstruction_assessments`` so delayed evaluator maintenance
    never blocks unrelated publication.
    """

    errors: list[str] = []
    by_subject: dict[str, Mapping[str, Any]] = {}
    for record_index, record in enumerate(records):
        subject_id = record.get("analysis_subject_id")
        if not isinstance(subject_id, str):
            errors.append(f"comparison discovery record[{record_index}] has no valid analysis_subject_id")
            continue
        if subject_id in by_subject:
            errors.append(f"duplicate comparison discovery analysis_subject_id: {subject_id}")
        by_subject[subject_id] = record
    for index, assessment in enumerate(assessments):
        label = f"assessment[{index}]"
        status = assessment.get("assessment_status")
        if status in HISTORICAL_ASSESSMENT_STATUSES:
            continue
        subject_id = assessment.get("analysis_subject_id")
        record = by_subject.get(subject_id) if isinstance(subject_id, str) else None
        if record is None:
            errors.append(f"{label}: unresolved current analysis_subject_id {subject_id!r}")
            continue
        if assessment.get("character_entity_id") != record.get("character_entity_id"):
            errors.append(f"{label}: character_entity_id differs from discovery record")
        scope = assessment.get("assessment_scope", {})
        if not isinstance(scope, dict):
            continue
        for field in ("continuity_id", "incarnation_id", "state_id"):
            if scope.get(field) != record.get(field):
                errors.append(f"{label}: assessment_scope.{field} differs from discovery record")
        if record.get("subject_kind") == "COMPOSITE_MODEL":
            if sorted(scope.get("component_subject_ids", [])) != sorted(
                record.get("component_subject_ids", [])
            ):
                errors.append(
                    f"{label}: composite assessment component_subject_ids must exactly equal "
                    "the canonical component set"
                )
        elif "component_subject_ids" in scope:
            errors.append(f"{label}: non-composite assessment stores component_subject_ids")
    comparison: GitSnapshot | None = None
    if comparison_commit is not None:
        try:
            comparison = GitSnapshot.from_commit(repository, comparison_commit)
        except DomainError as exc:
            errors.append(f"comparison commit: {exc}")
    evaluation = evaluate_reconstruction_assessments(
        assessments, repository, comparison=comparison
    )
    errors.extend(evaluation.errors)
    for index, item in evaluation.currentness.items():
        if item.recorded_status == "REVIEWED" and not item.effectively_current:
            errors.append(
                f"assessment[{index}]: assessment is REVIEWED but current comparison requires STALE"
            )
    return sorted(set(errors), key=lambda item: item.encode("utf-8"))


def decode_reconstruction_registry(data: bytes, label: str) -> list[tuple[int, dict[str, Any]]]:
    """Decode the production registry with its deterministic layout contract."""

    records = decode_jsonl_with_lines(data, label)
    if data and not data.endswith(b"\n"):
        raise DomainError(f"{label}: a nonempty registry must end with LF")
    if any(not line.strip() for line in data.split(b"\n")[:-1]):
        raise DomainError(f"{label}: blank lines are prohibited")
    identifiers = [record.get("assessment_id") for _line, record in records]
    if any(not isinstance(item, str) for item in identifiers):
        return records
    if len(identifiers) != len(set(identifiers)):
        raise DomainError(f"{label}: assessment_id values must be unique")
    if identifiers != sorted(identifiers, key=lambda item: item.encode("ascii")):  # type: ignore[union-attr]
        raise DomainError(f"{label}: records must be ordered by ASCII assessment_id")
    return records


def _frozen_claim_payload(record: Mapping[str, Any]) -> bytes:
    return json.dumps(
        {key: value for key, value in record.items() if key not in ASSESSMENT_LIFECYCLE_FIELDS},
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")


def reconstruction_registry_changes(
    base_records: Sequence[Mapping[str, Any]],
    candidate_records: Sequence[Mapping[str, Any]],
) -> tuple[set[str], list[str]]:
    """Return touched assessment IDs and historical-preservation failures.

    A record first enters as CANDIDATE, so historical statuses arise only from
    validated transitions. A published record is never deleted and its claim
    payload never changes. Only the lifecycle fields may move along
    ``ASSESSMENT_TRANSITIONS``.
    """

    errors: list[str] = []
    base = {
        record["assessment_id"]: record
        for record in base_records
        if isinstance(record.get("assessment_id"), str)
    }
    candidate = {
        record["assessment_id"]: record
        for record in candidate_records
        if isinstance(record.get("assessment_id"), str)
    }
    touched: set[str] = set()
    for assessment_id in sorted(set(base) - set(candidate)):
        errors.append(f"published assessment was removed: {assessment_id}")
    for assessment_id, record in candidate.items():
        previous = base.get(assessment_id)
        if previous is None:
            touched.add(assessment_id)
            if record.get("assessment_status") != "CANDIDATE":
                errors.append(
                    f"a newly published assessment must enter as CANDIDATE, not "
                    f"{record.get('assessment_status')}: {assessment_id}"
                )
            continue
        if _frozen_claim_payload(previous) == _frozen_claim_payload(record) and all(
            previous.get(field) == record.get(field) for field in ASSESSMENT_LIFECYCLE_FIELDS
        ):
            continue
        touched.add(assessment_id)
        if _frozen_claim_payload(previous) != _frozen_claim_payload(record):
            errors.append(
                f"published assessment claims are immutable; supersede instead: {assessment_id}"
            )
        before = previous.get("assessment_status")
        after = record.get("assessment_status")
        if after != before and after not in ASSESSMENT_TRANSITIONS.get(str(before), frozenset()):
            errors.append(
                f"prohibited assessment lifecycle transition {before} -> {after}: {assessment_id}"
            )
        if after == before:
            errors.append(
                f"lifecycle fields changed without a status transition: {assessment_id}"
            )
    return touched, errors


def load_reconstruction_policy(snapshot: GitSnapshot) -> tuple[str | None, list[str]]:
    """Validate the machine-readable publication gate and return its phase."""

    entry = snapshot.get(RECONSTRUCTION_POLICY_PATH)
    if entry is None or not entry.qualifies_as_evidence:
        return None, [f"missing tracked regular reconstruction policy: {RECONSTRUCTION_POLICY_PATH}"]
    try:
        document = decode_json(entry.data, RECONSTRUCTION_POLICY_PATH)
    except DomainError as exc:
        return None, [str(exc)]
    errors: list[str] = []
    expected_fields = {"schema", "publication_phase", "calibration_acceptance_record", "registry_layout"}
    if not isinstance(document, dict) or set(document) != expected_fields:
        return None, [f"{RECONSTRUCTION_POLICY_PATH} fields must be exactly {sorted(expected_fields)}"]
    if document["schema"] != RECONSTRUCTION_POLICY_SCHEMA:
        errors.append(f"{RECONSTRUCTION_POLICY_PATH}.schema is not recognized")
    if document["registry_layout"] != RECONSTRUCTION_REGISTRY_LAYOUT:
        errors.append(
            f"{RECONSTRUCTION_POLICY_PATH}.registry_layout must be {RECONSTRUCTION_REGISTRY_LAYOUT!r}, "
            "the layout this tooling reads and writes"
        )
    phase = document["publication_phase"]
    if phase not in RECONSTRUCTION_PUBLICATION_PHASES:
        errors.append(f"{RECONSTRUCTION_POLICY_PATH}.publication_phase is not recognized")
        phase = None
    record = document["calibration_acceptance_record"]
    if phase == "CALIBRATION" and record is not None:
        errors.append(
            f"{RECONSTRUCTION_POLICY_PATH}: the calibration phase has no acceptance record"
        )
    if phase == "ROUTINE":
        if not isinstance(record, str):
            errors.append(
                f"{RECONSTRUCTION_POLICY_PATH}: ROUTINE publication requires an owner "
                "calibration acceptance record"
            )
        else:
            try:
                validate_repository_path(record, ("governance/reports/",))
                target = snapshot.get(record)
                if target is None or not target.qualifies_as_evidence:
                    raise DomainError(f"calibration acceptance record is not tracked: {record}")
            except DomainError as exc:
                errors.append(f"{RECONSTRUCTION_POLICY_PATH}: {exc}")
    return (phase if not errors else None), errors


_CHECKED_SCHEMA_CLASSES: dict[str, Any] = {}


def _checked_schema(schema: Mapping[str, Any], label: str) -> tuple[str, Any]:
    """Return ``schema``'s canonical JSON form and its Draft 2020-12 validator class.

    Inspection and metaschema checking depend only on the schema's content, so
    an accepted schema is remembered by its canonical JSON form: validating a
    registry of many records against one schema checks that schema once rather
    than once per record. A rejected schema raises and is never remembered.
    """

    try:
        canonical = json.dumps(schema, sort_keys=True, ensure_ascii=False)
    except (TypeError, ValueError) as exc:
        raise DomainError(f"{label}: schema is not canonical JSON: {exc}") from exc
    accepted = _CHECKED_SCHEMA_CLASSES.get(canonical)
    if accepted is None:
        accepted = _check_schema_validator_class(schema, label)
        _CHECKED_SCHEMA_CLASSES[canonical] = accepted
    return canonical, accepted


def _schema_validator_class(schema: Mapping[str, Any], label: str) -> Any:
    return _checked_schema(schema, label)[1]


def _check_schema_validator_class(schema: Mapping[str, Any], label: str) -> Any:
    try:
        import jsonschema
    except ImportError as exc:
        raise DomainError(
            "jsonschema is unavailable; the separately approved offline dependency "
            "environment is required for Draft 2020-12 validation"
        ) from exc

    def inspect_refs(value: Any) -> None:
        if isinstance(value, dict):
            for keyword in ("$ref", "$dynamicRef", "$recursiveRef"):
                ref = value.get(keyword)
                if ref is not None and (not isinstance(ref, str) or not ref.startswith("#")):
                    raise DomainError(
                        f"{label}: remote or nonlocal {keyword} is prohibited: {ref!r}"
                    )
            for child in value.values():
                inspect_refs(child)
        elif isinstance(value, list):
            for child in value:
                inspect_refs(child)

    inspect_refs(schema)
    validator_class = jsonschema.validators.Draft202012Validator
    validator_class.check_schema(schema)
    return validator_class


def validate_schema_document(schema: Mapping[str, Any], label: str) -> None:
    _schema_validator_class(schema, label)


_DIAGNOSTIC_SOURCE_RE = re.compile(r"^[A-Za-z0-9_./-]{1,240}$")
_DIAGNOSTIC_SEGMENT_RE = re.compile(r"^[A-Za-z0-9_$.-]{1,80}$")


@dataclass(frozen=True)
class SchemaDiagnostic:
    repository_path: str
    line_number: int
    analysis_subject_id: str
    instance_path: str
    schema_path: str
    validator_keyword: str
    text: str

    def sort_key(self) -> tuple[bytes, int, bytes, bytes, bytes, bytes]:
        return (
            self.repository_path.encode("utf-8"),
            self.line_number,
            self.instance_path.encode("utf-8"),
            self.schema_path.encode("utf-8"),
            self.validator_keyword.encode("ascii"),
            self.text.encode("utf-8"),
        )

    def render(self) -> str:
        return (
            f"{self.repository_path}:line={self.line_number}:"
            f"instance={self.instance_path}:schema={self.schema_path}:"
            f"subject={self.analysis_subject_id}:validator={self.validator_keyword}: "
            f"{self.text}"
        )


_SCHEMA_DIAGNOSTIC_TEXT = {
    "additionalProperties": "object contains a disallowed property",
    "allOf": "value does not satisfy every required schema branch",
    "anyOf": "value does not satisfy a permitted schema branch",
    "const": "value does not equal the required constant",
    "contains": "array lacks a required matching item",
    "enum": "value is not a permitted enum member",
    "maxItems": "array has too many items",
    "maxLength": "string exceeds the permitted length",
    "minItems": "array has too few items",
    "minLength": "string is shorter than permitted",
    "not": "value satisfies a prohibited schema",
    "oneOf": "value does not satisfy exactly one schema branch",
    "pattern": "string violates the required grammar",
    "required": "object lacks a required property",
    "type": "value has an invalid JSON type",
    "uniqueItems": "array items are not unique",
}


def _schema_property_names(value: Any) -> set[str]:
    result: set[str] = set()
    if isinstance(value, Mapping):
        properties = value.get("properties")
        if isinstance(properties, Mapping):
            result.update(key for key in properties if isinstance(key, str))
        for child in value.values():
            result.update(_schema_property_names(child))
    elif isinstance(value, list):
        for child in value:
            result.update(_schema_property_names(child))
    return result


def _diagnostic_path(
    parts: Iterable[Any], *, allowed_strings: set[str] | None = None
) -> str:
    rendered: list[str] = []
    for part in parts:
        if isinstance(part, int) and part >= 0:
            rendered.append(f"[{part:012d}]")
        elif (
            isinstance(part, str)
            and _DIAGNOSTIC_SEGMENT_RE.fullmatch(part)
            and (allowed_strings is None or part in allowed_strings)
        ):
            rendered.append(part)
        else:
            rendered.append("<redacted>")
    return "<root>" if not rendered else "/" + "/".join(rendered)


# One private copy, validator and property-name set per accepted schema, and the
# diagnostics of each exact (schema, instance, source, line). A registry row is
# checked at every basis commit that contains it, and the result depends on
# nothing else, so the repeats are answered from here.
_SCHEMA_RUNTIMES: dict[str, tuple[Any, Any, frozenset[str]]] = {}
_SCHEMA_DIAGNOSTICS: dict[tuple[str, str, str, int], tuple[SchemaDiagnostic, ...]] = {}
_SCHEMA_DIAGNOSTICS_LIMIT = 65536


def _canonical_json_key(value: Any) -> str | None:
    """Return a key equal exactly when two plain JSON values are equal, else None.

    Only a value that survives the round trip is given a key, so a tuple, a
    non-string key or a non-finite number is never confused with its JSON form.
    """

    try:
        key = json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False)
        return key if json.loads(key) == value else None
    except (TypeError, ValueError, RecursionError):
        return None


def schema_diagnostics(
    instance: Any,
    schema: Mapping[str, Any],
    repository_path: str,
    *,
    line_number: int | None = None,
) -> list[SchemaDiagnostic]:
    canonical, validator_class = _checked_schema(schema, repository_path)
    runtime = _SCHEMA_RUNTIMES.get(canonical)
    if runtime is None:
        private = json.loads(canonical)
        runtime = (private, validator_class(private), frozenset(_schema_property_names(private)))
        _SCHEMA_RUNTIMES[canonical] = runtime
    private, validator, instance_properties = runtime
    # The shared runtime stands in only for a schema equal to its private copy.
    exact = private == schema
    if not exact:
        validator = validator_class(schema)
        instance_properties = frozenset(_schema_property_names(schema))
    source = (
        repository_path
        if _DIAGNOSTIC_SOURCE_RE.fullmatch(repository_path)
        else "<redacted-source>"
    )
    line = line_number if isinstance(line_number, int) and line_number > 0 else 0
    subject = "<unavailable>"
    if isinstance(instance, Mapping):
        candidate = instance.get("analysis_subject_id")
        if (
            isinstance(candidate, str)
            and len(candidate) <= 256
            and SUBJECT_ID_RE.fullmatch(candidate)
        ):
            subject = candidate
    instance_key = _canonical_json_key(instance) if exact else None
    cache_key = None if instance_key is None else (canonical, instance_key, source, line)
    if cache_key is not None and cache_key in _SCHEMA_DIAGNOSTICS:
        return list(_SCHEMA_DIAGNOSTICS[cache_key])
    result: list[SchemaDiagnostic] = []
    for error in validator.iter_errors(instance):
        instance_path = _diagnostic_path(
            error.absolute_path, allowed_strings=instance_properties
        )
        schema_path = _diagnostic_path(error.absolute_schema_path)
        keyword = error.validator if isinstance(error.validator, str) else "unknown"
        if not _DIAGNOSTIC_SEGMENT_RE.fullmatch(keyword):
            keyword = "unknown"
        result.append(
            SchemaDiagnostic(
                repository_path=source,
                line_number=line,
                analysis_subject_id=subject,
                instance_path=instance_path,
                schema_path=schema_path,
                validator_keyword=keyword,
                text=_SCHEMA_DIAGNOSTIC_TEXT.get(
                    keyword, "value violates a schema constraint"
                ),
            )
        )
    result.sort(key=SchemaDiagnostic.sort_key)
    if cache_key is not None:
        if len(_SCHEMA_DIAGNOSTICS) >= _SCHEMA_DIAGNOSTICS_LIMIT:
            _SCHEMA_DIAGNOSTICS.clear()
        _SCHEMA_DIAGNOSTICS[cache_key] = tuple(result)
    return result


def render_schema_diagnostics(diagnostics: Iterable[SchemaDiagnostic]) -> list[str]:
    unique = set(diagnostics)
    return [item.render() for item in sorted(unique, key=SchemaDiagnostic.sort_key)]


def schema_errors(
    instance: Any,
    schema: Mapping[str, Any],
    repository_path: str,
    *,
    line_number: int | None = None,
) -> list[str]:
    return render_schema_diagnostics(
        schema_diagnostics(
            instance,
            schema,
            repository_path,
            line_number=line_number,
        )
    )


def managed_worktree_directory(root: Path, prefix: str) -> Path:
    """Return the worktree directory of a managed output prefix, never through a symlink.

    The directory need not exist yet, but no existing component may be a
    symlink or a non-directory, so writes and stale-output removal stay inside
    the repository.
    """

    current = root
    for part in PurePosixPath(prefix.rstrip("/")).parts:
        current = current / part
        if current.is_symlink() or (current.exists() and not current.is_dir()):
            raise DomainError(
                f"refusing to write {prefix}: {current.relative_to(root).as_posix()} "
                "is a symlink or not a directory"
            )
    return current


def atomic_write_text(path: Path, text: str) -> None:
    data = text.encode("utf-8")
    if b"\r" in data or data.startswith(b"\xef\xbb\xbf"):
        raise DomainError("generated output must be UTF-8 without BOM and LF-only")
    temporary = path.with_name(f".{path.name}.tmp")
    if temporary.exists():
        raise DomainError(f"refusing to overwrite preexisting temporary file: {temporary}")
    try:
        temporary.write_bytes(data)
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()
