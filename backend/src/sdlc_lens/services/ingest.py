"""Allow-list for structured records that sit beside the markdown.

One policy, used by the local walk, the tarball extract and the Trees manifest.
A path that does not classify is ignored. A path that classifies and then breaks
a cap is still recorded, unparsed, so a breach is visible on the sync rather
than dropped.
"""

from __future__ import annotations

from pathlib import Path, PurePosixPath

# Caps from RFC-01M46B5Y. Evidence JSONL stays off (decision D1).
JSON_CAP = 1 * 1024 * 1024
JSONL_CAP_BYTES = 5 * 1024 * 1024
JSONL_CAP_LINES = 50_000
PROJECT_CAP = 50 * 1024 * 1024

# Bump when the record adapters change. A stored row below this epoch is
# re-parsed from the bytes already held, not downloaded again.
RECORD_EPOCH = 1


def classify(rel_path: str) -> str | None:
    """The record kind for a repo-relative path, or None when it is not admitted.

    Dot-directories (including ``.local/``) never classify. Only the three
    allow-listed shapes do: a report JSON, a run-record JSON, and ``lessons.jsonl``.
    """
    norm = rel_path.replace("\\", "/").lstrip("/")
    parts = PurePosixPath(norm).parts
    if not parts or any(part.startswith(".") for part in parts):
        return None
    name = parts[-1]
    if norm == "lessons.jsonl":
        return "lessons"
    if (
        len(parts) == 2
        and parts[0] == "reports"
        and name.startswith("RPT")
        and name.endswith(".json")
    ):
        return "report"
    if (
        len(parts) == 3
        and parts[0] == "reports"
        and parts[1] == "runs"
        and name.startswith("RUN-")
        and name.endswith(".json")
    ):
        return "run"
    return None


def cap_reason(kind: str, raw: bytes) -> str | None:
    """Why these bytes must not be parsed, or None when they are inside the cap."""
    if kind == "lessons":
        if len(raw) > JSONL_CAP_BYTES:
            return f"lessons.jsonl is {len(raw)} bytes, over the {JSONL_CAP_BYTES}-byte cap"
        text = raw.decode("utf-8", errors="replace")
        lines = text.count("\n") + (0 if text.endswith("\n") or text == "" else 1)
        if lines > JSONL_CAP_LINES:
            return f"lessons.jsonl has {lines} lines, over the {JSONL_CAP_LINES}-line cap"
        return None
    if len(raw) > JSON_CAP:
        return f"{kind} record is {len(raw)} bytes, over the {JSON_CAP}-byte cap"
    return None


def walk_records(root: Path) -> dict[str, bytes]:
    """Allow-listed files under ``root``. Symlinks are never followed or returned."""
    found: dict[str, bytes] = {}
    if not root.is_dir():
        return found
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if classify(rel) is None:
            continue
        found[rel] = path.read_bytes()
    return found
