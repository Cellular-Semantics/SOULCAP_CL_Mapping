"""Rebuild every generated output in documented order, or check it is current.

``soulcap-rebuild`` runs the pipeline stages from docs/pipeline.md in order.
By default it runs only the offline steps, which rebuild from files already in
the working tree. The steps that need the network (``soulcap-sync``,
``soulcap-cl-pro``, ``soulcap-cache-terms``, the lexical OLS4 search and
``soulcap-check-ids``) run only with ``--online``.

``--check`` copies the working tree into a temporary directory, runs the
offline steps there, and compares each output with the committed one. It prints
the differences and exits 1 if any differ. It never touches the real files and
never uses the network. A step whose inputs are missing is skipped with a
message that names them: ``data/`` is gitignored (the Google Sheet snapshot may
not be redistributed), so CI can check only the outputs whose inputs are all
committed.

For a rebuild to be byte-for-byte repeatable, generators must not write the
wall-clock time, absolute paths or unstable ordering. ``soulcap-rebuild`` sets
``SOULCAP_DETERMINISTIC=1`` (see ``repro.py``) so generated timestamps become a
constant placeholder; comparison ignores CRLF vs LF.

Usage::

    soulcap-rebuild                 # offline steps, in place
    soulcap-rebuild --online        # also the network steps
    soulcap-rebuild --check         # compare, change nothing; exit 1 on a difference
    soulcap-rebuild --list          # show the steps and their inputs
    soulcap-rebuild --only sssom --only audit
"""

from __future__ import annotations

import argparse
import difflib
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

from soulcap_cl_mapping import repro

REPO_ROOT = Path(__file__).resolve().parents[2]

# What the temporary copy for --check contains. Everything a step reads or
# links to; big caches (.venv, .git, citation_traversal) are left out.
MIRROR_DIRS = (
    "src",
    "mappings",
    "marker_mappings",
    "literature",
    "reports",
    "data",
    "docs",
    "archive",
)
MIRROR_FILES = ("pyproject.toml", "README.md", "MARKER_SYNTAX.md")
MIRROR_SKIP = shutil.ignore_patterns(
    "__pycache__", "*.pyc", "citation_traversal", "citation_traversal_archives"
)

SYNC_INPUT = "data/marker_combinations.csv"
CL_PRO_TSV = "reports/cl_pro_relationships.tsv"


@dataclass(frozen=True)
class Step:
    """One pipeline stage.

    ``entry`` is ``module:function`` (a CLI ``main``). ``needs`` are repo-relative
    inputs that must exist for the step to run. ``outputs`` are repo-relative
    files or directories the step regenerates; ``--check`` compares them.
    ``ok_codes`` are exit codes that still mean the outputs were written.
    """

    name: str
    command: str
    entry: str
    args: tuple[str, ...] = ()
    needs: tuple[str, ...] = ()
    outputs: tuple[str, ...] = ()
    online: bool = False
    ok_codes: tuple[int, ...] = (0,)
    note: str = ""


ENTITIES = "mappings/soulcap_entities.tsv"
CURATED = "mappings/curated_mappings.tsv"
MARKER_REGISTRY = "marker_mappings/marker_protein_gene.csv"

# Order follows docs/pipeline.md: source data, CL reference data, matching,
# mapping export, then the audit and evaluation tools that read all of those.
STEPS: tuple[Step, ...] = (
    Step(
        "sync",
        "soulcap-sync",
        "soulcap_cl_mapping.sync_sheets:main",
        outputs=(SYNC_INPUT, "reports/marker_validation.md"),
        online=True,
        note="downloads the live Google Sheet; the snapshot is not reproducible",
    ),
    Step(
        "cl-pro",
        "soulcap-cl-pro",
        "soulcap_cl_mapping.cl_pro:main",
        outputs=(
            CL_PRO_TSV,
            "reports/cl_pro_relationships.md",
            "reports/cl_pro_relationships.provenance.json",
        ),
        online=True,
        note="queries Ubergraph; records the CL and PRO versions it had loaded",
    ),
    Step(
        "hgnc",
        "soulcap-hgnc",
        "soulcap_cl_mapping.hgnc_map:main",
        needs=(CL_PRO_TSV,),
        outputs=(CL_PRO_TSV,),
        online=True,
        note="adds the hgnc_id and hgnc_symbol columns that soulcap-cl-pro does not "
        "write (Monarch Node Normalizer); must follow cl-pro",
    ),
    Step(
        "cl-go",
        "soulcap-cl-go",
        "soulcap_cl_mapping.cl_go:main",
        outputs=(
            "reports/cl_go_relationships.tsv",
            "reports/cl_go_relationships.provenance.json",
        ),
        online=True,
        note="queries Ubergraph for CL's GO-complex marker axioms (used by default "
        "wherever marker evidence is computed); records the CL and GO versions",
    ),
    Step(
        "cache-terms",
        "soulcap-cache-terms",
        "soulcap_cl_mapping.candidate_index:cache_main",
        args=("--database", "{oak_db}", "--out", "reports/cl_lexical_cache.json"),
        needs=("{oak_db}",),
        outputs=("reports/cl_lexical_cache.json",),
        online=True,
        note="reads the local OAK CL database, which `soulcap-oak-match` downloads",
    ),
    Step(
        "validate-markers",
        "soulcap-validate",
        "soulcap_cl_mapping.marker_syntax:main",
        needs=(SYNC_INPUT,),
        outputs=("reports/marker_validation.md",),
        ok_codes=(0, 1),
    ),
    Step(
        "evidence-views",
        "soulcap-evidence views",
        "soulcap_cl_mapping.literature_evidence:main",
        args=("views",),
        needs=("literature/evidence.tsv", ENTITIES),
        outputs=("literature/by_cell_type", "literature/by_marker"),
    ),
    Step(
        "match-batch",
        "soulcap-match --batch",
        "soulcap_cl_mapping.cl_match:main",
        args=("--batch",),
        needs=(SYNC_INPUT, CL_PRO_TSV),
        outputs=("reports/candidate_cl_mappings_batch.tsv",),
        note="marker-axiom scoring only; the lexical agreement report needs --online",
    ),
    Step(
        "match-lexical",
        "soulcap-match --batch --lexical",
        "soulcap_cl_mapping.cl_match:main",
        args=("--batch", "--lexical"),
        needs=(SYNC_INPUT, CL_PRO_TSV),
        outputs=(
            "reports/candidate_cl_mappings_batch.tsv",
            "reports/candidate_cl_mappings_agreement.tsv",
        ),
        online=True,
        note="adds the name-based OLS4 search and the agreement report",
    ),
    Step(
        "sssom",
        "soulcap-sssom",
        "soulcap_cl_mapping.sssom_export:main",
        needs=(SYNC_INPUT, ENTITIES, CURATED, CL_PRO_TSV),
        outputs=(
            "reports/candidate_cl_mappings.sssom.tsv",
            "reports/candidate_cl_mappings.md",
            "reports/candidate_cl_mappings.sssom.provenance.json",
        ),
    ),
    Step(
        "resolved",
        "soulcap-resolved",
        "soulcap_cl_mapping.resolved_types:main",
        needs=(SYNC_INPUT, ENTITIES, CURATED, CL_PRO_TSV, MARKER_REGISTRY),
        outputs=(
            "reports/fully_resolved_cell_types.tsv",
            "reports/fully_resolved_cl_terms.tsv",
            "reports/fully_resolved_summary.md",
        ),
    ),
    Step(
        "resolution-audit",
        "soulcap-resolution-audit",
        "soulcap_cl_mapping.resolution_audit:main",
        needs=(SYNC_INPUT, ENTITIES, CURATED, CL_PRO_TSV, MARKER_REGISTRY),
        outputs=(
            "reports/marker_resolution_audit.json",
            "reports/marker_resolution_audit.md",
            "reports/marker_resolution_audit.tsv",
        ),
    ),
    Step(
        "evaluate",
        "soulcap-evaluate",
        "soulcap_cl_mapping.evaluation:main",
        args=("--marker-map", MARKER_REGISTRY),
        needs=(
            SYNC_INPUT,
            ENTITIES,
            CURATED,
            CL_PRO_TSV,
            MARKER_REGISTRY,
            "marker_mappings/marker_resolution.tsv",
            "mappings/matcher_benchmark.tsv",
        ),
        note="explicit marker-policy resolution, as the committed evaluation was made",
        outputs=(
            "reports/matcher_evaluation.json",
            "reports/matcher_evaluation.md",
            "reports/matcher_evaluation.tsv",
        ),
    ),
    Step(
        "audit",
        "soulcap-audit",
        "soulcap_cl_mapping.audit:main",
        needs=(SYNC_INPUT, ENTITIES, CURATED, CL_PRO_TSV, MARKER_REGISTRY),
        outputs=(
            "reports/audit_data.json",
            "reports/audit_summary.md",
            "reports/audit_dashboard.html",
        ),
    ),
    Step(
        "check-ids",
        "soulcap-check-ids",
        "soulcap_cl_mapping.id_check:main",
        args=("--root", "."),
        online=True,
        note="checks every ontology ID against OLS4, UniProt and HGNC; writes nothing tracked",
    ),
)

# Generated outputs that --check deliberately does not compare, with the reason.
NOT_CHECKED = {
    "reports/marker_combinations_proposed.xlsx": (
        "binary workbook with embedded timestamps (soulcap-propose-sheet)"
    ),
    "marker_mappings/marker_tokens.csv": (
        "marker_mappings/ is curated; soulcap-tokens is run by hand"
    ),
    "reports/cl_pro_relationships.*": "online: Ubergraph (soulcap-cl-pro)",
    "reports/cl_go_relationships.*": "online: Ubergraph (soulcap-cl-go)",
    "reports/cl_lexical_cache.json": "online: needs the OAK CL database",
    "reports/candidate_cl_mappings_agreement.tsv": "online: OLS4 lexical search",
}


def oak_db_path() -> Path:
    """Where OAK caches the CL database (``~/.data/oaklib/cl.db``)."""
    return Path.home() / ".data" / "oaklib" / "cl.db"


def _resolve(items: tuple[str, ...]) -> tuple[str, ...]:
    return tuple(
        oak_db_path().as_posix() if item == "{oak_db}" else item for item in items
    )


def missing_inputs(step: Step, root: Path) -> list[str]:
    """Inputs the step needs that do not exist under ``root``."""
    missing = []
    for need in _resolve(step.needs):
        path = Path(need)
        if not (path if path.is_absolute() else root / path).exists():
            missing.append(need)
    return missing


def select_steps(
    online: bool, only: list[str] | None = None, steps: tuple[Step, ...] = STEPS
) -> list[Step]:
    """The steps to run, in order. Online steps replace nothing; they are added."""
    chosen = [s for s in steps if online or not s.online]
    if online:
        # match-lexical writes a superset of match-batch's output; drop the plain one.
        chosen = [s for s in chosen if s.name != "match-batch"]
    if only:
        unknown = sorted(set(only) - {s.name for s in steps})
        if unknown:
            raise ValueError(f"unknown step(s): {', '.join(unknown)}")
        chosen = [s for s in steps if s.name in only]
    return chosen


def step_env(root: Path, deterministic: bool = True) -> dict[str, str]:
    """Environment for a step. Online steps record the real query date."""
    env = dict(os.environ)
    if deterministic:
        env[repro.DETERMINISTIC_ENV] = "1"
    else:
        env.pop(repro.DETERMINISTIC_ENV, None)
    env["PYTHONPATH"] = str(root / "src") + os.pathsep + env.get("PYTHONPATH", "")
    env["PYTHONUTF8"] = "1"
    return env


def run_step(step: Step, root: Path) -> int:
    """Run one step as a subprocess rooted at ``root`` and return its exit code."""
    module, func = step.entry.split(":")
    code = (
        "import sys; from importlib import import_module; "
        f"sys.exit(getattr(import_module({module!r}), {func!r})(sys.argv[1:]))"
    )
    args = _resolve(step.args)
    proc = subprocess.run(
        [sys.executable, "-c", code, *args],
        cwd=root,
        env=step_env(root, deterministic=not step.online),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode not in step.ok_codes:
        tail = (proc.stderr or proc.stdout).strip().splitlines()[-8:]
        print("\n".join("    " + line for line in tail), file=sys.stderr)
    return proc.returncode


# --------------------------------------------------------------------------- #
# Comparison
# --------------------------------------------------------------------------- #
def _normalise(data: bytes) -> str:
    return data.decode("utf-8", errors="replace").replace("\r\n", "\n")


def output_files(root: Path, output: str) -> dict[str, Path]:
    """Files an output names, keyed by POSIX path relative to ``root``."""
    path = root / output
    if path.is_dir():
        return {
            p.relative_to(root).as_posix(): p
            for p in sorted(path.rglob("*"))
            if p.is_file()
        }
    return {output: path} if path.is_file() else {}


def compare_output(
    committed_root: Path, rebuilt_root: Path, output: str, max_diff_lines: int = 20
) -> list[str]:
    """Differences between the committed and rebuilt version of one output."""
    old = output_files(committed_root, output)
    new = output_files(rebuilt_root, output)
    problems = []
    for rel in sorted(old.keys() | new.keys()):
        if rel not in new:
            problems.append(f"{rel}: committed, but the rebuild did not produce it")
        elif rel not in old:
            problems.append(f"{rel}: produced by the rebuild, but not committed")
        else:
            a = _normalise(old[rel].read_bytes())
            b = _normalise(new[rel].read_bytes())
            if a != b:
                diff = list(
                    difflib.unified_diff(
                        a.splitlines(),
                        b.splitlines(),
                        "committed/" + rel,
                        "rebuilt/" + rel,
                        n=0,
                        lineterm="",
                    )
                )
                shown = [line[:200] for line in diff[:max_diff_lines]]
                more = len(diff) - len(shown)
                if more > 0:
                    shown.append(f"... {more} more diff line(s)")
                problems.append(
                    f"{rel}: differs\n" + "\n".join("    " + s for s in shown)
                )
    return problems


def make_mirror(root: Path, dest: Path) -> None:
    """Copy the parts of the working tree the offline steps read into ``dest``."""
    for name in MIRROR_DIRS:
        if (root / name).is_dir():
            shutil.copytree(root / name, dest / name, ignore=MIRROR_SKIP)
    for name in MIRROR_FILES:
        if (root / name).is_file():
            shutil.copy2(root / name, dest / name)


# --------------------------------------------------------------------------- #
# Orchestration
# --------------------------------------------------------------------------- #
def check(steps: list[Step], root: Path = REPO_ROOT) -> int:
    """Regenerate in a temporary copy and compare. Returns the exit code."""
    failures: list[str] = []
    skipped: list[tuple[str, list[str]]] = []
    compared = 0
    with tempfile.TemporaryDirectory(prefix="soulcap-rebuild-") as tmp:
        mirror = Path(tmp)
        make_mirror(root, mirror)
        for step in steps:
            missing = missing_inputs(step, root)
            if missing:
                skipped.append((step.name, missing))
                print(f"SKIP  {step.name}: missing {', '.join(missing)}")
                continue
            code = run_step(step, mirror)
            if code not in step.ok_codes:
                failures.append(f"{step.name}: {step.command} exited {code}")
                print(f"FAIL  {step.name}: exited {code}")
                continue
            problems = []
            for output in step.outputs:
                problems += compare_output(root, mirror, output)
                compared += 1
            if problems:
                failures += [f"{step.name}: {p}" for p in problems]
                print(f"DIFF  {step.name}")
            else:
                print(f"OK    {step.name}")
    if skipped:
        print(
            "\nNot checked (inputs not in this checkout): "
            + "; ".join(f"{name} (needs {', '.join(m)})" for name, m in skipped)
        )
    if failures:
        print("\nDifferences:")
        for line in failures:
            print("  " + line)
        print(
            "\nRun `uv run soulcap-rebuild` to regenerate, review the diff, and commit."
        )
        return 1
    print(f"\nAll {compared} checked output(s) match the committed files.")
    return 0


def rebuild(steps: list[Step], root: Path = REPO_ROOT) -> int:
    """Run the steps in place. Returns 1 if any step failed."""
    failed = []
    for step in steps:
        missing = missing_inputs(step, root)
        if missing:
            print(f"SKIP  {step.name}: missing {', '.join(missing)}")
            continue
        print(f"RUN   {step.name}: {step.command}")
        code = run_step(step, root)
        if code not in step.ok_codes:
            failed.append(step.name)
            print(f"FAIL  {step.name}: exited {code}")
    if failed:
        print(f"\nFailed: {', '.join(failed)}")
        return 1
    print("\nRebuild finished.")
    return 0


def list_steps(steps: tuple[Step, ...] = STEPS) -> str:
    lines = []
    for number, s in enumerate(steps, 1):
        kind = "online " if s.online else "offline"
        needs = ", ".join(_resolve(s.needs)) or "-"
        lines.append(f"{number:2d}. {kind}  {s.name:17s} {s.command}")
        lines.append(f"      needs: {needs}")
        lines.append(f"      writes: {', '.join(s.outputs) or '-'}")
        if s.note:
            lines.append(f"      note: {s.note}")
    lines.append("")
    lines.append("Not compared by --check:")
    lines += [f"  {path}: {why}" for path, why in NOT_CHECKED.items()]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="soulcap-rebuild", description=__doc__.splitlines()[0]
    )
    parser.add_argument(
        "--online",
        action="store_true",
        help="Also run the steps that use the network (sync, cl-pro, ...).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Regenerate in a temporary copy and compare with the committed "
        "files; exit 1 if any differ. Offline only.",
    )
    parser.add_argument(
        "--only",
        action="append",
        metavar="STEP",
        help="Run only this step (repeatable).",
    )
    parser.add_argument("--list", action="store_true", help="List the steps and exit.")
    args = parser.parse_args(argv)
    if args.list:
        print(list_steps())
        return 0
    if args.check and args.online:
        print("error: --check never uses the network; drop --online", file=sys.stderr)
        return 2
    try:
        steps = select_steps(args.online, args.only)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.check:
        # Steps named with --only that are online cannot be checked.
        steps = [s for s in steps if not s.online]
        os.environ.pop("SOURCE_DATE_EPOCH", None)
        return check(steps)
    return rebuild(steps)


if __name__ == "__main__":
    raise SystemExit(main())
