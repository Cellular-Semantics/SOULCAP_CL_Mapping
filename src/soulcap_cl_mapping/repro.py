"""Small helpers that keep generated outputs reproducible.

* :func:`generated_utc` / :func:`generated_date` replace direct wall-clock
  calls in generators. ``SOURCE_DATE_EPOCH`` (the reproducible-builds
  convention) wins when set. ``soulcap-rebuild`` sets ``SOULCAP_DETERMINISTIC=1``
  so that a rebuild writes a constant placeholder instead of the time, which
  lets a regenerated file be compared byte for byte with the committed one.
* :func:`posix_rel` writes repo-relative paths with forward slashes, so a
  provenance file made on Windows equals the one made on Linux.
* :func:`sha256_file` is the one hashing helper for provenance sidecars.
"""

from __future__ import annotations

import hashlib
import os
from datetime import datetime, timezone
from pathlib import Path

DETERMINISTIC_ENV = "SOULCAP_DETERMINISTIC"
DETERMINISTIC_PLACEHOLDER = "not recorded (deterministic rebuild)"


def is_deterministic() -> bool:
    """True when a deterministic rebuild asked generators not to record the time."""
    return os.environ.get(DETERMINISTIC_ENV, "") not in ("", "0")


def _epoch() -> datetime | None:
    raw = os.environ.get("SOURCE_DATE_EPOCH", "").strip()
    if not raw:
        return None
    try:
        return datetime.fromtimestamp(int(raw), timezone.utc)
    except (ValueError, OverflowError, OSError):
        return None


def generated_utc(now: datetime | None = None) -> str:
    """ISO timestamp for a generated file (see module docstring)."""
    epoch = _epoch()
    if epoch is not None:
        return epoch.isoformat()
    if is_deterministic():
        return DETERMINISTIC_PLACEHOLDER
    return (now or datetime.now(timezone.utc)).isoformat()


def generated_date(now: datetime | None = None) -> str:
    """ISO date (YYYY-MM-DD) for a generated file (see module docstring)."""
    epoch = _epoch()
    if epoch is not None:
        return epoch.date().isoformat()
    if is_deterministic():
        return DETERMINISTIC_PLACEHOLDER
    return (now or datetime.now(timezone.utc)).date().isoformat()


def posix_rel(path: Path, root: Path) -> str:
    """Path relative to ``root`` with forward slashes; absolute POSIX if outside."""
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def sha256_file(path: Path) -> str:
    return sha256_bytes(Path(path).read_bytes())
