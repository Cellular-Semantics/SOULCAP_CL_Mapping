"""Pack the gitignored citation-traversal snippet cache into a release archive.

``reports/citation_traversal/`` holds every snippet the ASTA ``snippet_search``
tool returned during a citation-traversal run (see ``snippet_cache.py``). It is
gitignored, so a run's quotes cannot be re-checked by someone who only has the
repository. This command packs the whole directory into one dated, byte-for-byte
reproducible ``.tar.gz`` plus a JSON manifest with a SHA-256 for the archive and
for every file in it, written to a gitignored directory. Attach both to a GitHub
release by hand; this command never creates a release.

Usage::

    soulcap-archive-snippets
    soulcap-archive-snippets --source other/cache --out-dir out/ --date 2026-12-04
"""

from __future__ import annotations

import argparse
import gzip
import io
import json
import sys
import tarfile
from pathlib import Path

from soulcap_cl_mapping import repro

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE = REPO_ROOT / "reports" / "citation_traversal"
DEFAULT_OUT_DIR = REPO_ROOT / "reports" / "citation_traversal_archives"
ARCHIVE_STEM = "citation_traversal"


def list_files(source: Path) -> list[Path]:
    """Every file under ``source``, in sorted POSIX-path order."""
    return sorted(
        (p for p in source.rglob("*") if p.is_file()),
        key=lambda p: p.relative_to(source).as_posix(),
    )


def build_archive(
    source: Path, out_dir: Path, stamp: str | None = None
) -> tuple[Path, Path]:
    """Write ``<stem>_<date>.tar.gz`` and ``<stem>_<date>.manifest.json``.

    The archive is deterministic: members are sorted, with fixed owner, mode and
    modification time, and the gzip header carries no timestamp, so the same
    cache always gives the same SHA-256. Paths inside are relative to ``source``.
    """
    files = list_files(source)
    if not files:
        raise ValueError(f"no files under {source}: nothing to archive")
    stamp = stamp or repro.generated_date()
    out_dir.mkdir(parents=True, exist_ok=True)
    archive = out_dir / f"{ARCHIVE_STEM}_{stamp}.tar.gz"
    manifest = out_dir / f"{ARCHIVE_STEM}_{stamp}.manifest.json"

    entries = []
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for path in files:
            rel = path.relative_to(source).as_posix()
            data = path.read_bytes()
            entries.append(
                {"path": rel, "bytes": len(data), "sha256": repro.sha256_bytes(data)}
            )
            info = tarfile.TarInfo(name=rel)
            info.size = len(data)
            info.mtime = 0
            info.mode = 0o644
            info.uid = info.gid = 0
            info.uname = info.gname = ""
            tar.addfile(info, io.BytesIO(data))
    with (
        archive.open("wb") as raw,
        gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz,
    ):
        gz.write(buffer.getvalue())

    record = {
        "archive": archive.name,
        "archive_sha256": repro.sha256_file(archive),
        "archive_bytes": archive.stat().st_size,
        "date": stamp,
        "source": "reports/citation_traversal/",
        "file_count": len(entries),
        "files": entries,
    }
    manifest.write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    return archive, manifest


def verify_archive(archive: Path, manifest: Path) -> list[str]:
    """Problems found when checking an archive against its manifest (empty = ok)."""
    record = json.loads(manifest.read_text(encoding="utf-8"))
    problems = []
    if repro.sha256_file(archive) != record["archive_sha256"]:
        problems.append("archive hash differs from the manifest")
    with tarfile.open(archive, "r:gz") as tar:
        found = {}
        for member in tar.getmembers():
            fh = tar.extractfile(member)
            if fh is not None:
                found[member.name] = repro.sha256_bytes(fh.read())
    expected = {e["path"]: e["sha256"] for e in record["files"]}
    for name in sorted(expected.keys() | found.keys()):
        if expected.get(name) != found.get(name):
            problems.append(f"{name}: differs or is missing")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="soulcap-archive-snippets", description=__doc__.splitlines()[0]
    )
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    parser.add_argument("--date", help="YYYY-MM-DD for the file name (default: today)")
    parser.add_argument(
        "--verify",
        nargs=2,
        metavar=("ARCHIVE", "MANIFEST"),
        type=Path,
        help="Check an existing archive against its manifest instead of building.",
    )
    args = parser.parse_args(argv)
    try:
        if args.verify:
            problems = verify_archive(*args.verify)
            for line in problems:
                print(line, file=sys.stderr)
            print("OK" if not problems else f"{len(problems)} problem(s)")
            return 1 if problems else 0
        archive, manifest = build_archive(args.source, args.out_dir, args.date)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {archive} and {manifest}")
    print("Attach both to a GitHub release by hand; no release was created.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
