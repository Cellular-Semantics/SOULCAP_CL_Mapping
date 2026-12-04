"""Build a proposed, corrected copy of SOULCAP's ``Marker Combinations`` sheet.

Agreed with David and Dr. Diehl on 9 Nov 2026: fixes go into a *copy* of the
sheet for Kelly to sign off, never straight into the master. The copy adds our
local SOULCAP IDs, rewrites marker strings into the standard form, fills in
only the CL mappings that match by name alone, and highlights every changed
cell. Separate tabs list each change, the few questions for Kelly, and every
CL proposal with its review status.

Inputs are the synced cache (``soulcap-sync``), the entity registry, the
curated mappings, the CL lexical cache and a small curated table of
judgement-call fixes (``reports/proposed_sheet_overrides.tsv``). Nothing here
is a decision source; the workbook is regenerable.

Usage:
    soulcap-propose-sheet            # writes reports/marker_combinations_proposed.xlsx
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections.abc import Callable, Iterable
from typing import Any
from dataclasses import dataclass, field
from pathlib import Path

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill

from soulcap_cl_mapping.marker_syntax import (
    MARKER_COLUMNS,
    Expression,
    MarkerSyntaxError,
    parse_expression,
    validate_expression,
)
from soulcap_cl_mapping.registry import entity_index, read_table, row_id

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SOURCE = ROOT / "data" / "marker_combinations.csv"
DEFAULT_ENTITIES = ROOT / "mappings" / "soulcap_entities.tsv"
DEFAULT_MAPPINGS = ROOT / "mappings" / "curated_mappings.tsv"
DEFAULT_OVERRIDES = ROOT / "reports" / "proposed_sheet_overrides.tsv"
DEFAULT_LEXICAL = ROOT / "reports" / "cl_lexical_cache.json"
DEFAULT_OUT = ROOT / "reports" / "marker_combinations_proposed.xlsx"

ID_COLUMN = "SOULCAP ID"
CL_COLUMN = "OLS CL identifier"
MATCH_COLUMN = "CL match type (proposed)"
LABEL_COLUMN = "CL label (proposed)"
PHENOTYPIC_COLUMNS = ("Required phenotypic markers", "Ideal phenotypic markers")

CHANGED = PatternFill("solid", fgColor="FFF2CC")  # yellow: we changed it
CHECK = PatternFill("solid", fgColor="F8CBAD")  # orange: Kelly please check
HEADER = Font(bold=True)

_TCR_FULL = {"delta": "d", "gamma": "g", "beta": "b", "alpha": "a"}


def _tcr(m: re.Match[str]) -> str:
    chain = m.group(1).lower()
    return f"TCRV{_TCR_FULL.get(chain, chain)}{m.group(2)}"


@dataclass(frozen=True)
class Rule:
    """A general rewrite applied to every marker cell, old rows and new."""

    rule_id: str
    explanation: str  # written for Kelly
    pattern: re.Pattern[str]
    replacement: str | Callable[[re.Match[str]], str]

    def apply(self, value: str) -> str:
        return self.pattern.sub(self.replacement, value)


RULES: tuple[Rule, ...] = (
    Rule(
        "tcr_v_gene_name",
        "TCR V-gene names written as one word, matching TCRVa24 and TCRVa7.2 "
        "elsewhere in the sheet. A space means AND, so 'TCR V delta 2+' was "
        "read as four separate markers.",
        re.compile(
            r"\bTCR ?[Vv] ?(delta|gamma|beta|alpha|[dgbaDGBA]) ?(\d+(?:\.\d+)?)"
        ),
        _tcr,
    ),
    Rule(
        "multiword_name_underscore",
        "Multi-word reagent names joined with an underscore, as agreed on "
        "20 Oct 2026 (e.g. MR1_Tetramer). A space means AND, so 'MR1 Tetramer+' "
        "was read as two markers.",
        re.compile(r"(?<=[A-Za-z0-9.\-]) (?=Tetramer\b)"),
        "_",
    ),
    Rule(
        "spacing",
        "Extra spaces removed (spacing only; the meaning is unchanged).",
        re.compile(r" {2,}"),
        " ",
    ),
)
RULE_TEXT = {r.rule_id: r.explanation for r in RULES}


def normalise(value: str) -> tuple[str, list[str]]:
    """Apply every rule; return the new value and the ids of rules that fired."""
    fired: list[str] = []
    for rule in RULES:
        new = rule.apply(value)
        if new != value:
            fired.append(rule.rule_id)
            value = new
    stripped = value.strip()
    if stripped != value and "spacing" not in fired:
        fired.append("spacing")
    return stripped, fired


def unqualified_markers(expr: str) -> list[str]:
    """Markers with no +/-/hi/lo/int, not even through an enclosing group."""
    try:
        tree = parse_expression(expr)
    except MarkerSyntaxError:
        return []
    found: list[str] = []

    def walk(node: Expression, qualified: bool) -> None:
        if node.operator == "atom":
            if not node.qualifier and not qualified:
                found.append(node.marker)
            return
        inherited = qualified or (node.operator == "group" and bool(node.qualifier))
        for child in node.children:
            walk(child, inherited)

    walk(tree, False)
    return found


def _norm_name(text: str) -> str:
    text = text.lower().replace("/", " ").replace("-", " ")
    text = re.sub(r"\bcells\b", "cell", text)
    return " ".join(text.split())


def load_synonyms(path: Path) -> dict[str, list[str]]:
    """CL id -> [label, exact synonyms...] from the lexical cache."""
    data = json.loads(path.read_text(encoding="utf-8"))
    return {
        t["cl_id"]: [t["label"], *t.get("exact_synonyms", [])] for t in data["terms"]
    }


def name_match(row: dict, mapping: dict, synonyms: dict[str, list[str]]) -> bool:
    """True when a curated Exact, not-uncertain proposal matches by name alone."""
    if mapping.get("match_type") != "Exact" or mapping.get("uncertain"):
        return False
    names = {
        _norm_name(row.get(k, "")) for k in ("Full Name", "synonym", "Abbreviation")
    }
    labels = synonyms.get(mapping["cl_id"], [mapping.get("cl_label", "")])
    return bool((names - {""}) & {_norm_name(x) for x in labels})


@dataclass
class Change:
    sheet_row: int
    subject_id: str
    abbreviation: str
    column: str
    current: str
    proposed: str
    reason: str
    check: bool  # Kelly please check


@dataclass
class Question:
    subject_ids: str
    abbreviations: str
    column: str
    current: str
    question: str


@dataclass
class Proposal:
    columns: list[str]
    rows: list[dict]
    changes: list[Change] = field(default_factory=list)
    questions: list[Question] = field(default_factory=list)
    cl_rows: list[dict] = field(default_factory=list)
    still_invalid: list[Change] = field(default_factory=list)


def _clean(value: object) -> str:
    return "" if value is None else str(value)


def build_proposal(
    source_rows: list[dict],
    columns: list[str],
    index: dict,
    mappings: dict[str, dict],
    overrides: dict[tuple[str, str], dict],
    synonyms: dict[str, list[str]],
) -> Proposal:
    out_columns = [ID_COLUMN, *columns]
    at = (
        out_columns.index(CL_COLUMN) + 1
        if CL_COLUMN in out_columns
        else len(out_columns)
    )
    out_columns[at:at] = [LABEL_COLUMN, MATCH_COLUMN]
    proposal = Proposal(columns=out_columns, rows=[])
    empty_required: list[tuple[str, str]] = []

    for i, src in enumerate(source_rows):
        sheet_row = i + 2
        row = {k: _clean(src.get(k)) for k in columns}
        sid = row_id(row, index)
        abbr = row.get("Abbreviation", "").strip()
        new = {ID_COLUMN: sid, **row, LABEL_COLUMN: "", MATCH_COLUMN: ""}

        for col in MARKER_COLUMNS:
            if col not in row:
                continue
            current = row[col]
            if not current.strip():
                if col == "Required phenotypic markers":
                    empty_required.append((sid, abbr))
                continue
            proposed, fired = normalise(current)
            reasons = [RULE_TEXT[r] for r in fired]
            check = False
            override = overrides.get((sid, col))
            if override:
                if " ".join(proposed.split()) == " ".join(
                    override["current_value"].split()
                ):
                    proposed = override["proposed_value"]
                    reasons.append(override["reason"])
                    check = override.get("needs_kelly", "yes").strip().lower() != "no"
                else:
                    proposal.questions.append(
                        Question(
                            sid,
                            abbr,
                            col,
                            current,
                            "Our proposed fix was written for an earlier version of this "
                            "cell, which has since changed. Please check it.",
                        )
                    )
            if proposed != current:
                change = Change(
                    sheet_row,
                    sid,
                    abbr,
                    col,
                    current,
                    proposed,
                    " ".join(reasons),
                    check,
                )
                proposal.changes.append(change)
                new[col] = proposed
            error = validate_expression(proposed)
            if error:
                proposal.still_invalid.append(
                    Change(sheet_row, sid, abbr, col, current, proposed, error, True)
                )
                proposal.questions.append(
                    Question(
                        sid,
                        abbr,
                        col,
                        proposed,
                        f"This cell still can't be read ({error}). What was intended?",
                    )
                )
            elif col in PHENOTYPIC_COLUMNS:
                bare = unqualified_markers(proposed)
                if bare:
                    proposal.questions.append(
                        Question(
                            sid,
                            abbr,
                            col,
                            proposed,
                            "These markers have no +, -, hi, lo or int, so the cell lists "
                            f"markers rather than a phenotype: {', '.join(bare)}. "
                            "Which way should each one go?",
                        )
                    )

        mapping = mappings.get(sid)
        if mapping:
            obvious = name_match(row, mapping, synonyms)
            sheet_cl = row.get(CL_COLUMN, "").strip()
            if sheet_cl:
                status = (
                    "already in the sheet; agrees with our proposal"
                    if sheet_cl == mapping["cl_id"]
                    else "already in the sheet; DIFFERS from our proposal"
                )
            elif obvious:
                status = "filled in (matches by name)"
                new[CL_COLUMN] = mapping["cl_id"]
                proposal.changes.append(
                    Change(
                        sheet_row,
                        sid,
                        abbr,
                        CL_COLUMN,
                        "",
                        mapping["cl_id"],
                        f"CL term '{mapping['cl_label']}' has the same name as this cell "
                        "type.",
                        False,
                    )
                )
            else:
                status = "awaiting Dr. Diehl's review (marker-based or not an exact name match)"
            if new[CL_COLUMN] == mapping["cl_id"]:
                new[LABEL_COLUMN] = mapping["cl_label"]
                new[MATCH_COLUMN] = mapping["match_type"]
            proposal.cl_rows.append(
                {
                    "sheet_row": sheet_row,
                    "subject_id": sid,
                    "abbreviation": abbr,
                    "full_name": row.get("Full Name", "").strip(),
                    "cl_id": mapping["cl_id"],
                    "cl_label": mapping["cl_label"],
                    "match_type": mapping["match_type"],
                    "status": status,
                }
            )
        proposal.rows.append(new)

    if empty_required:
        proposal.questions.append(
            Question(
                "; ".join(s for s, _ in empty_required),
                "; ".join(a for _, a in empty_required),
                "Required phenotypic markers",
                "",
                f"{len(empty_required)} cell types have no required phenotypic "
                "markers. Should each one inherit its parent's markers, or will "
                "markers be added?",
            )
        )
    return proposal


def load_overrides(path: Path) -> dict[tuple[str, str], dict]:
    if not path.exists():
        return {}
    return {(r["subject_id"], r["column"]): r for r in read_table(path)}


def read_source(path: Path) -> tuple[list[str], list[dict]]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        rows = list(reader)
        return list(reader.fieldnames or []), rows


# --------------------------------------------------------------------------- #
# Workbook
# --------------------------------------------------------------------------- #
README_LINES = (
    "Proposed corrections to the SOULCAP Marker Combinations sheet",
    "",
    "This is a copy. Nothing in SOULCAP's master sheet has been changed.",
    "",
    "Tab 'Marker Combinations (proposed)': the sheet with our fixes. A SOULCAP ID "
    "column is added on the left so each cell type can be tracked even if rows move.",
    "   Yellow cell = we changed it. Orange cell = we changed it but are not sure; "
    "please check. Hover over a cell to see the original value.",
    "Tab 'Changes': every changed cell, old and new value, and why. Please mark "
    "'Agree?' yes or no (or leave a comment).",
    "Tab 'For Kelly': the few questions we can't answer ourselves.",
    "Tab 'CL mappings': our proposed Cell Ontology term for each cell type. Only the "
    "ones that match by name are filled into the sheet; the rest are with Dr. Diehl.",
    "",
    "The SOULCAP IDs (SOULCAP:SC000001 ...) are local IDs from the CL mapping "
    "project, not official SOULCAP identifiers.",
)


def _autosize(ws: Any, widths: dict[int, int]) -> None:
    for col_idx, width in widths.items():
        ws.column_dimensions[ws.cell(row=1, column=col_idx).column_letter].width = width


def _table(ws: Any, header: list[str], rows: Iterable[list], widths: list[int]) -> None:
    ws.append(header)
    for cell in ws[1]:
        cell.font = HEADER
    for values in rows:
        ws.append(values)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    _autosize(ws, {i + 1: w for i, w in enumerate(widths)})
    ws.freeze_panes = "A2"


def write_workbook(proposal: Proposal, path: Path) -> Path:
    wb = Workbook()
    ws_readme = wb.active
    assert ws_readme is not None
    ws_readme.title = "Read me"
    for line in README_LINES:
        ws_readme.append([line])
    ws_readme["A1"].font = Font(bold=True, size=13)
    ws_readme.column_dimensions["A"].width = 120

    ws = wb.create_sheet("Marker Combinations (proposed)")
    ws.append(proposal.columns)
    for cell in ws[1]:
        cell.font = HEADER
    for row in proposal.rows:
        ws.append([row.get(c, "") for c in proposal.columns])
    col_at = {c: i + 1 for i, c in enumerate(proposal.columns)}
    for ch in proposal.changes:
        cell = ws.cell(row=ch.sheet_row, column=col_at[ch.column])
        cell.fill = CHECK if ch.check else CHANGED
        cell.comment = Comment(
            f"Was: {ch.current or '(empty)'}\n\n{ch.reason}", "CL mapping project"
        )
    ws.freeze_panes = "C2"

    _table(
        wb.create_sheet("Changes"),
        [
            "Sheet row",
            "SOULCAP ID",
            "Cell type",
            "Column",
            "Current value",
            "Proposed value",
            "Why",
            "Please check?",
            "Agree? (yes/no)",
            "Comment",
        ],
        (
            [
                c.sheet_row,
                c.subject_id,
                c.abbreviation,
                c.column,
                c.current,
                c.proposed,
                c.reason,
                "yes" if c.check else "",
                "",
                "",
            ]
            for c in proposal.changes
        ),
        [9, 18, 18, 22, 50, 50, 50, 10, 12, 30],
    )
    _table(
        wb.create_sheet("For Kelly"),
        [
            "SOULCAP ID(s)",
            "Cell type(s)",
            "Column",
            "Current value",
            "Question",
            "Answer",
        ],
        (
            [q.subject_ids, q.abbreviations, q.column, q.current, q.question, ""]
            for q in proposal.questions
        ),
        [20, 24, 22, 50, 60, 40],
    )
    _table(
        wb.create_sheet("CL mappings"),
        [
            "Sheet row",
            "SOULCAP ID",
            "Cell type",
            "Full name",
            "Proposed CL ID",
            "CL label",
            "Match type",
            "Status",
        ],
        (
            [
                r["sheet_row"],
                r["subject_id"],
                r["abbreviation"],
                r["full_name"],
                r["cl_id"],
                r["cl_label"],
                r["match_type"],
                r["status"],
            ]
            for r in proposal.cl_rows
        ),
        [9, 18, 18, 30, 13, 40, 10, 45],
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    return path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    ap.add_argument("--entities", type=Path, default=DEFAULT_ENTITIES)
    ap.add_argument("--mappings", type=Path, default=DEFAULT_MAPPINGS)
    ap.add_argument("--overrides", type=Path, default=DEFAULT_OVERRIDES)
    ap.add_argument("--lexical", type=Path, default=DEFAULT_LEXICAL)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = ap.parse_args(argv)

    if not args.source.exists():
        print(
            f"error: {args.source} not found; run soulcap-sync first", file=sys.stderr
        )
        return 1
    columns, rows = read_source(args.source)
    mappings = {r["subject_id"]: r for r in read_table(args.mappings)}
    proposal = build_proposal(
        rows,
        columns,
        entity_index(args.entities),
        mappings,
        load_overrides(args.overrides),
        load_synonyms(args.lexical),
    )
    write_workbook(proposal, args.out)
    n_markers = sum(c.column in MARKER_COLUMNS for c in proposal.changes)
    n_cl = sum(c.column == CL_COLUMN for c in proposal.changes)
    print(
        f"{len(rows)} rows; {n_markers} marker cells changed "
        f"({sum(c.check for c in proposal.changes)} flagged to check); "
        f"{n_cl} CL IDs filled; {len(proposal.questions)} questions for Kelly; "
        f"{len(proposal.still_invalid)} cells still invalid"
    )
    print(f"  -> {args.out}")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
