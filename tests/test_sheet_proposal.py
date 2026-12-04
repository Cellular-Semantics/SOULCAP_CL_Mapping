"""Tests for soulcap_cl_mapping.sheet_proposal (the proposed sheet copy)."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import openpyxl
import pytest

from soulcap_cl_mapping import sheet_proposal as sp
from soulcap_cl_mapping.registry import identity_key, profile_signature

COLUMNS = [
    "Ready for OLS",
    "WB or PBMC",
    "Parent",
    "Abbreviation",
    "Full Name",
    "synonym",
    "Type of Match",
    "OLS CL identifier",
    "Required exclusion",
    "Ideal exclusion",
    "Required phenotypic markers",
    "Ideal phenotypic markers",
    "CL Mapping Notes",
]
MONO_BAD = "CD56- CD19- ([CD123hi]- CD303-) ([CD123hi|CD193-)"
MONO_FIX = "CD56- CD19- ([CD123hi]- CD303-) ([CD123hi]-|CD193-)"


def _row(abbr: str, name: str, **kw: str) -> dict:
    row = dict.fromkeys(COLUMNS, "")
    row.update({"Abbreviation": abbr, "Full Name": name}, **kw)
    return row


def _rows() -> list[dict]:
    req = "Required phenotypic markers"
    return [
        _row("Neut", "Neutrophil", **{req: "live/ CD45+  CD16+ "}),
        _row(
            "Mono",
            "Monocyte",
            **{
                "OLS CL identifier": "CL:0000576",
                "Required exclusion": MONO_BAD,
                req: "CD14+",
            },
        ),
        _row("Vd2", "", **{req: "CD3+ TCR V delta 2+ (TCRVa7.2+|MR1 Tetramer+)"}),
        _row("Th", "", **{req: "CD4+ (CD183|CXCR3) [CD25 CD127]-"}),
        _row("Tcm", ""),
        _row("BDN", "Double Negative B cells", **{req: "CD19+"}),
        _row("Bad", "", **{req: "CD3+ (CD4+"}),
        _row("Odd", "Odd cell", **{"OLS CL identifier": "CL:0000001", req: "CD2+"}),
    ]


def _index(rows: list[dict]) -> dict:
    return {
        (*identity_key(r), profile_signature(r)): f"SOULCAP:SC{i + 1:06d}"
        for i, r in enumerate(rows)
    }


MAPPINGS = {
    "SOULCAP:SC000001": {
        "cl_id": "CL:0000775",
        "cl_label": "neutrophil",
        "match_type": "Exact",
        "uncertain": "",
    },
    "SOULCAP:SC000002": {
        "cl_id": "CL:0000576",
        "cl_label": "monocyte",
        "match_type": "Exact",
        "uncertain": "",
    },
    "SOULCAP:SC000006": {
        "cl_id": "CL:0000981",
        "cl_label": "double negative memory B cell",
        "match_type": "Exact",
        "uncertain": "",
    },
    "SOULCAP:SC000008": {
        "cl_id": "CL:0000002",
        "cl_label": "other",
        "match_type": "Broad",
        "uncertain": "",
    },
}
SYNONYMS = {
    "CL:0000775": ["neutrophil"],
    "CL:0000576": ["monocyte"],
    "CL:0000981": ["double negative memory B cell"],
}
OVERRIDES = {
    ("SOULCAP:SC000002", "Required exclusion"): {
        "current_value": MONO_BAD,
        "proposed_value": MONO_FIX,
        "reason": "bracket guess",
        "needs_kelly": "yes",
    }
}


@pytest.fixture
def proposal() -> sp.Proposal:
    rows = _rows()
    return sp.build_proposal(rows, COLUMNS, _index(rows), MAPPINGS, OVERRIDES, SYNONYMS)


@pytest.mark.parametrize(
    "value,expected,rules",
    [
        ("TCR V delta 2+", "TCRVd2+", ["tcr_v_gene_name"]),
        ("TCR V gamma 9+/-", "TCRVg9+/-", ["tcr_v_gene_name"]),
        ("TCR Vd1- TCR VB11+", "TCRVd1- TCRVb11+", ["tcr_v_gene_name"]),
        ("TCRva24+", "TCRVa24+", ["tcr_v_gene_name"]),
        ("TCRVa24-Ja18+ TCRVa7.2+", "TCRVa24-Ja18+ TCRVa7.2+", []),
        (
            "(TCRVa7.2+|MR1 Tetramer+)",
            "(TCRVa7.2+|MR1_Tetramer+)",
            ["multiword_name_underscore"],
        ),
        (
            "CD1d-a-GalCer Tetramer+",
            "CD1d-a-GalCer_Tetramer+",
            ["multiword_name_underscore"],
        ),
        ("CD3+  CD4+", "CD3+ CD4+", ["spacing"]),
        (" CD3+ ", "CD3+", ["spacing"]),
        ("TCRab+ TCRgd-", "TCRab+ TCRgd-", []),
    ],
)
def test_normalise(value, expected, rules):
    assert sp.normalise(value) == (expected, rules)


def test_unqualified_markers():
    assert sp.unqualified_markers("CD4+ (CD183|CXCR3) [CD25 CD127]-") == [
        "CD183",
        "CXCR3",
    ]
    assert sp.unqualified_markers("CD3+ (CD4+") == []  # unparseable: not reported here


def test_name_match_rules():
    row = {"Full Name": "alpha/beta T cell"}
    exact = {"cl_id": "X", "cl_label": "alpha-beta T cell", "match_type": "Exact"}
    assert sp.name_match(row, exact, {})
    assert not sp.name_match(row, {**exact, "match_type": "Broad"}, {})
    assert not sp.name_match(row, {**exact, "uncertain": "true"}, {})
    assert sp.name_match(
        {"Full Name": "T lymphocyte"},
        {"cl_id": "CL:1", "cl_label": "T cell", "match_type": "Exact"},
        {"CL:1": ["T cell", "T lymphocyte"]},
    )


def test_ids_and_marker_changes(proposal):
    rows = {r["Abbreviation"]: r for r in proposal.rows}
    assert rows["Neut"][sp.ID_COLUMN] == "SOULCAP:SC000001"
    assert rows["Neut"]["Required phenotypic markers"] == "live/ CD45+ CD16+"
    assert (
        rows["Vd2"]["Required phenotypic markers"]
        == "CD3+ TCRVd2+ (TCRVa7.2+|MR1_Tetramer+)"
    )
    assert rows["Mono"]["Required exclusion"] == MONO_FIX
    mono = next(c for c in proposal.changes if c.abbreviation == "Mono")
    assert mono.check and "bracket guess" in mono.reason
    assert proposal.columns[:2] == [sp.ID_COLUMN, "Ready for OLS"]
    at = proposal.columns.index(sp.CL_COLUMN)
    assert proposal.columns[at + 1 : at + 3] == [sp.LABEL_COLUMN, sp.MATCH_COLUMN]


def test_cl_mappings(proposal):
    rows = {r["Abbreviation"]: r for r in proposal.rows}
    assert rows["Neut"][sp.CL_COLUMN] == "CL:0000775"
    assert rows["Neut"][sp.MATCH_COLUMN] == "Exact"
    assert rows["BDN"][sp.CL_COLUMN] == ""  # name differs: left for Dr. Diehl
    status = {r["abbreviation"]: r["status"] for r in proposal.cl_rows}
    assert status["Neut"] == "filled in (matches by name)"
    assert status["Mono"].endswith("agrees with our proposal")
    assert status["Odd"].endswith("DIFFERS from our proposal")
    assert status["BDN"].startswith("awaiting Dr. Diehl")
    assert rows["Odd"][sp.CL_COLUMN] == "CL:0000001"  # never overwrite the sheet


def test_questions(proposal):
    text = [q.question for q in proposal.questions]
    assert any("CD183, CXCR3" in t for t in text)
    assert any("still can't be read" in t for t in text)
    assert any(t.startswith("1 cell types have no required") for t in text)
    assert [c.abbreviation for c in proposal.still_invalid] == ["Bad"]


def test_stale_override_becomes_question():
    rows = _rows()
    rows[1]["Required exclusion"] = "CD56- CD19-"  # Kelly edited the cell since
    p = sp.build_proposal(rows, COLUMNS, _index(rows), MAPPINGS, OVERRIDES, SYNONYMS)
    assert any("earlier version" in q.question for q in p.questions)
    assert next(r for r in p.rows if r["Abbreviation"] == "Mono")[
        "Required exclusion"
    ] == ("CD56- CD19-")


def test_write_workbook(proposal, tmp_path):
    out = sp.write_workbook(proposal, tmp_path / "out.xlsx")
    wb = openpyxl.load_workbook(out)
    assert wb.sheetnames == [
        "Read me",
        "Marker Combinations (proposed)",
        "Changes",
        "For Kelly",
        "CL mappings",
    ]
    ws = wb["Marker Combinations (proposed)"]
    col = [c.value for c in ws[1]].index("Required exclusion") + 1
    mono = ws.cell(row=3, column=col)
    assert mono.value == MONO_FIX
    assert mono.fill.fgColor.rgb.endswith("F8CBAD")
    assert "Was: " + MONO_BAD in mono.comment.text
    changes = list(wb["Changes"].iter_rows(values_only=True))
    assert changes[0][-2] == "Agree? (yes/no)"
    assert len(changes) == len(proposal.changes) + 1


def _write_tsv(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def test_main(tmp_path, capsys):
    rows = _rows()
    src = tmp_path / "mc.csv"
    with src.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    ent = tmp_path / "ent.tsv"
    _write_tsv(
        ent,
        [
            {
                "subject_id": sid,
                "Abbreviation": k[0],
                "Parent": k[1],
                "WB or PBMC": k[2],
                "profile_signature": k[3],
            }
            for k, sid in _index(rows).items()
        ],
    )
    maps = tmp_path / "maps.tsv"
    _write_tsv(maps, [{"subject_id": k, **v} for k, v in MAPPINGS.items()])
    over = tmp_path / "over.tsv"
    _write_tsv(
        over,
        [
            {
                "subject_id": "SOULCAP:SC000002",
                "column": "Required exclusion",
                "current_value": MONO_BAD,
                "proposed_value": MONO_FIX,
                "reason": "guess",
                "needs_kelly": "yes",
            }
        ],
    )
    lex = tmp_path / "lex.json"
    lex.write_text(
        json.dumps(
            {
                "terms": [
                    {"cl_id": k, "label": v[0], "exact_synonyms": []}
                    for k, v in SYNONYMS.items()
                ]
            }
        ),
        encoding="utf-8",
    )
    out = tmp_path / "out.xlsx"
    args = [
        "--source",
        str(src),
        "--entities",
        str(ent),
        "--mappings",
        str(maps),
        "--overrides",
        str(over),
        "--lexical",
        str(lex),
        "--out",
        str(out),
    ]
    assert sp.main(args) == 0
    assert out.exists()
    assert "1 CL IDs filled" in capsys.readouterr().out
    assert sp.load_overrides(tmp_path / "missing.tsv") == {}
    assert sp.main(["--source", str(tmp_path / "nope.csv")]) == 1
