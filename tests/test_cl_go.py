"""Tests for soulcap_cl_mapping.cl_go and the opt-in GO-complex matching.

Ubergraph is never queried: every fetch takes an injectable ``query_fn``.
"""

from __future__ import annotations

import argparse
import csv
import json

import pytest

from soulcap_cl_mapping import cl_go, cl_match, cl_pro
from soulcap_cl_mapping import evaluation as ev
from tests.test_audit import snapshot as snapshot
from tests.test_evaluation import benchmark

OBO = cl_pro.OBO
AB_T = f"{OBO}CL_0000789"  # alpha-beta T cell
GD_T = f"{OBO}CL_0000798"  # gamma-delta T cell
TCR_AB = f"{OBO}GO_0042105"  # alpha-beta T cell receptor complex
TCR_GD = f"{OBO}GO_0042106"  # gamma-delta T cell receptor complex
NUCLEUS = f"{OBO}GO_0005634"
HAS_PMP = f"{OBO}RO_0002104"
HAS_PART = f"{OBO}BFO_0000051"
LACKS_PMP = f"{OBO}CL_4030046"


def query_fn_for(responses: dict[str, list[dict]]):
    def query_fn(query: str) -> list[dict]:
        if query not in responses:
            raise AssertionError(f"unexpected query: {query[:80]}")
        return responses[query]

    return query_fn


def ubergraph(versions: list[dict] | None = None):
    edge = {"clab": "alpha-beta T cell", "rlab": "has plasma membrane part"}
    return query_fn_for(
        {
            cl_go.GO_ASSERTED_QUERY: [
                {"cell": AB_T, "r": HAS_PMP, "go": TCR_AB},
                {"cell": GD_T, "r": LACKS_PMP, "go": TCR_AB},
            ],
            cl_go.GO_RELATIONSHIPS_QUERY: [
                {
                    "cell": AB_T,
                    "r": HAS_PMP,
                    "go": TCR_AB,
                    "golab": "alpha-beta T cell receptor complex",
                    **edge,
                },
                # second label for the same edge: collapsed
                {"cell": AB_T, "r": HAS_PMP, "go": TCR_AB, "clab": "ab T cell"},
                # super-property of has plasma membrane part: pruned
                {"cell": AB_T, "r": HAS_PART, "go": TCR_AB, "rlab": "has part"},
                # inferred-only edge on an asserted GO term: kept, asserted False
                {
                    "cell": GD_T,
                    "r": LACKS_PMP,
                    "go": TCR_AB,
                    "clab": "gamma-delta T cell",
                },
                {"cell": f"{OBO}CL_0000084", "r": LACKS_PMP, "go": TCR_AB},
                # GO term never asserted on any cell: dropped
                {"cell": AB_T, "r": HAS_PART, "go": NUCLEUS},
            ],
            cl_pro.SUBPROPERTY_QUERY: [{"sub": HAS_PMP, "super": HAS_PART}],
            cl_go.VERSION_QUERY: versions
            if versions is not None
            else [
                {
                    "o": cl_go.VERSION_ONTOLOGIES["cl"],
                    "v": "http://purl.obolibrary.org/obo/cl/releases/2026-06-08/cl-base.owl",
                    "i": "2026-06-08",
                },
                {"o": cl_go.VERSION_ONTOLOGIES["go"], "v": "go-v"},
                {"o": "http://example.org/other.owl", "v": "ignored"},
            ],
        }
    )


# --------------------------------------------------------------------------- #
# Ubergraph table
# --------------------------------------------------------------------------- #
def test_fetch_go_relationships_filters_collapses_and_prunes():
    rels = cl_go.fetch_go_relationships(ubergraph())
    keyed = {(r["cell"], r["relation"], r["go"]): r for r in rels}
    assert set(keyed) == {
        (AB_T, HAS_PMP, TCR_AB),
        (GD_T, LACKS_PMP, TCR_AB),
        (f"{OBO}CL_0000084", LACKS_PMP, TCR_AB),
    }
    ab = keyed[(AB_T, HAS_PMP, TCR_AB)]
    assert ab["asserted"] is True
    assert ab["sense"] == "positive"
    # Two labels in the results: the alphabetically first wins, so every run
    # writes the same one.
    assert ab["cell_label"] == "ab T cell"
    assert ab["go_label"] == "alpha-beta T cell receptor complex"
    assert keyed[(f"{OBO}CL_0000084", LACKS_PMP, TCR_AB)]["asserted"] is False
    # relation with no label falls back to its CURIE
    assert keyed[(GD_T, LACKS_PMP, TCR_AB)]["relation_label"] == "CL:4030046"


def test_render_tsv_compacts_ids_and_sorts():
    text = cl_go.render_tsv(cl_go.fetch_go_relationships(ubergraph()))
    lines = text.splitlines()
    assert lines[0].split("\t") == cl_go.TSV_COLUMNS
    first = lines[1].split("\t")
    assert first[0] == "CL:0000084"
    assert first[6] == "GO:0042105"
    assert len(lines) == 4


def test_fetch_versions_reads_and_falls_back():
    versions = cl_go.fetch_versions(ubergraph())
    assert versions["cl"]["version_info"] == "2026-06-08"
    assert versions["go"]["version_iri"] == "go-v"
    assert versions["go"]["version_info"] == cl_pro.UNRECORDED

    def broken(query: str):
        raise RuntimeError("offline")

    fallback = cl_go.fetch_versions(broken)
    assert fallback["cl"]["version_iri"] == cl_pro.UNRECORDED


def test_generate_writes_table_and_provenance(tmp_path):
    tsv = cl_go.generate(tmp_path, ubergraph(), endpoint="http://example.org/sparql")
    assert tsv == tmp_path / "cl_go_relationships.tsv"
    record = json.loads((tmp_path / cl_go.PROVENANCE_NAME).read_text())
    assert record["endpoint"] == "http://example.org/sparql"
    assert record["go_version"]["version_iri"] == "go-v"
    assert set(record["query_sha256"]) == set(cl_go.QUERIES)
    assert record["tsv"] == "cl_go_relationships.tsv"


# --------------------------------------------------------------------------- #
# Token -> GO map
# --------------------------------------------------------------------------- #
def write_tsv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    return path


def map_row(**over):
    return {
        "marker_token": "TCRab",
        "go_id": "GO:0042105",
        "go_label": "alpha-beta T cell receptor complex",
        "status": "trial",
        "evidence_ids": "EV1",
        "rationale": "pan alpha-beta TCR antibodies bind the assembled complex",
        **over,
    }


@pytest.fixture
def evidence(tmp_path):
    fields = ["evidence_id", "marker_token", "verified", "superseded_by"]
    rows = [
        {
            "evidence_id": "EV1",
            "marker_token": "TCRab",
            "verified": "yes",
            "superseded_by": "",
        },
        {
            "evidence_id": "EV2",
            "marker_token": "TCRab",
            "verified": "no",
            "superseded_by": "",
        },
        {
            "evidence_id": "EV3",
            "marker_token": "IgD",
            "verified": "yes",
            "superseded_by": "",
        },
        {
            "evidence_id": "EV4",
            "marker_token": "TCRab",
            "verified": "yes",
            "superseded_by": "EV1",
        },
        {
            "evidence_id": "EV5",
            "marker_token": "TCRgd",
            "verified": "yes",
            "superseded_by": "",
        },
    ]
    return write_tsv(tmp_path / "evidence.tsv", fields, rows)


def test_load_go_map_accepts_verified_evidence(tmp_path, evidence):
    path = write_tsv(
        tmp_path / "map.tsv",
        cl_go.MAP_COLUMNS,
        [
            map_row(),
            map_row(
                marker_token="TCRgd",
                go_id="GO:0042106",
                status="approved",
                evidence_ids="EV5",
            ),
        ],
    )
    assert cl_go.load_go_map(path, evidence) == {
        "GO:0042105": {"TCRAB"},
        "GO:0042106": {"TCRGD"},
    }


@pytest.mark.parametrize(
    "row, message",
    [
        (map_row(go_id="PR:000001"), "bad token or GO ID"),
        (map_row(marker_token=""), "bad token or GO ID"),
        (map_row(status="proposed"), "valid status"),
        (map_row(rationale=" "), "valid status"),
        (map_row(evidence_ids=""), "cites no evidence"),
        (map_row(evidence_ids="EV2"), "EV2"),  # not verified
        (map_row(evidence_ids="EV3"), "EV3"),  # another marker
        (map_row(evidence_ids="EV4"), "EV4"),  # superseded
        (map_row(evidence_ids="EV9"), "EV9"),  # missing
    ],
)
def test_load_go_map_rejects_bad_rows(tmp_path, evidence, row, message):
    path = write_tsv(tmp_path / "map.tsv", cl_go.MAP_COLUMNS, [row])
    with pytest.raises(ValueError, match=message):
        cl_go.load_go_map(path, evidence)


def test_load_go_map_rejects_duplicates_and_columns(tmp_path, evidence):
    dup = write_tsv(tmp_path / "dup.tsv", cl_go.MAP_COLUMNS, [map_row(), map_row()])
    with pytest.raises(ValueError, match="duplicate"):
        cl_go.load_go_map(dup, evidence)
    cols = write_tsv(
        tmp_path / "cols.tsv",
        ["marker_token", "go_id"],
        [{"marker_token": "X", "go_id": "GO:0000001"}],
    )
    with pytest.raises(ValueError, match="expected columns"):
        cl_go.load_go_map(cols, evidence)


def test_load_go_map_without_evidence_check(tmp_path):
    path = write_tsv(
        tmp_path / "map.tsv", cl_go.MAP_COLUMNS, [map_row(evidence_ids="EV9")]
    )
    assert cl_go.load_go_map(path, evidence=None) == {"GO:0042105": {"TCRAB"}}


def test_committed_go_map_cites_verified_evidence():
    """The committed trial map only loads once every cited quote is verified."""
    go_map = cl_go.load_go_map()
    assert go_map["GO:0042105"] == {"TCRAB"}
    assert go_map["GO:0042106"] == {"TCRGD"}
    assert {"IGD", "IGM", "IGG", "IGA", "IGE"} == {
        t
        for go in ("GO:0071738", "GO:0071753", "GO:0071735", "GO:0071745", "GO:0071742")
        for t in go_map[go]
    }


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def test_main_check_map_generate_and_error(tmp_path, monkeypatch, evidence, capsys):
    path = write_tsv(tmp_path / "map.tsv", cl_go.MAP_COLUMNS, [map_row()])
    monkeypatch.setattr(cl_go, "DEFAULT_GO_MAP", path)
    monkeypatch.setattr(cl_go, "DEFAULT_EVIDENCE", evidence)
    monkeypatch.setattr(cl_go.load_go_map, "__defaults__", (path, evidence))
    assert cl_go.main(["--check-map"]) == 0
    assert "1 token" in capsys.readouterr().out

    fake = ubergraph()
    monkeypatch.setattr(cl_go, "run_sparql", lambda query, endpoint=None: fake(query))
    assert cl_go.main(["--reports-dir", str(tmp_path / "out")]) == 0
    assert (tmp_path / "out" / "cl_go_relationships.tsv").exists()

    def broken(query, endpoint=None):
        raise RuntimeError("offline")

    monkeypatch.setattr(cl_go, "run_sparql", broken)
    assert cl_go.main(["--reports-dir", str(tmp_path / "out2")]) == 1
    assert "error: offline" in capsys.readouterr().err


# --------------------------------------------------------------------------- #
# Matcher integration (opt-in)
# --------------------------------------------------------------------------- #
GO_ROWS = [
    {
        "cell": "CL:0000789",
        "cell_label": "alpha-beta T cell",
        "sense": "positive",
        "go": "GO:0042105",
        "relation": "RO:0002104",
        "asserted": "True",
    },
    {
        "cell": "CL:0000798",
        "cell_label": "gamma-delta T cell",
        "sense": "positive",
        "go": "GO:0042106",
        "relation": "RO:0002104",
        "asserted": "True",
    },
    {
        "cell": "CL:0000798",
        "cell_label": "gamma-delta T cell",
        "sense": "other",
        "go": "GO:0042106",
        "relation": "x",
        "asserted": "True",
    },
    {
        "cell": "CL:0000789",
        "cell_label": "alpha-beta T cell",
        "sense": "positive",
        "go": "GO:0005634",
        "relation": "BFO:0000051",
        "asserted": "True",
    },
]
GO_MAP = {"GO:0042105": {"TCRAB"}, "GO:0042106": {"TCRGD"}}
PRO_ROWS = [
    {
        "cell": "CL:0000789",
        "cell_label": "alpha-beta T cell",
        "sense": "positive",
        "cd_synonym": "CD4 (label)",
        "pr": "PR:000001004",
    },
]


def test_build_cl_index_is_unchanged_without_go():
    plain = cl_match.build_cl_index(PRO_ROWS)
    assert cl_match.build_cl_index(PRO_ROWS, go_rows=GO_ROWS) == plain
    assert cl_match.build_cl_index(PRO_ROWS, go_map=GO_MAP) == plain
    assert "CL:0000798" not in plain


def test_build_cl_index_adds_mapped_go_axioms():
    index = cl_match.build_cl_index(PRO_ROWS, go_rows=GO_ROWS, go_map=GO_MAP)
    assert index["CL:0000789"]["positive"] == {"CD4", "TCRAB"}
    # a CL term with only GO axioms becomes a scorable (not lexical-only) entry
    assert index["CL:0000798"]["positive"] == {"TCRGD"}
    assert not index["CL:0000798"].get("lexical_only")
    paths = index["CL:0000798"]["resolution_evidence"][0]["paths"]
    assert paths == [{"via": "go_complex", "go": "GO:0042106", "tokens": ["TCRGD"]}]


def test_go_axioms_score_and_disqualify():
    index = cl_match.build_cl_index(PRO_ROWS, go_rows=GO_ROWS, go_map=GO_MAP)
    required = cl_match.extract_marker_clauses("TCRgd+ TCRab-")
    scored = {r["cl_id"]: r for r in cl_match.score_cl_terms(index, required, [])}
    assert scored["CL:0000798"]["matched"] == ["TCRGD+"]
    assert not scored["CL:0000798"]["disqualified"]
    assert scored["CL:0000789"]["disqualified"]  # alpha-beta T cell has TCRab


def test_go_tokens_expand_to_registry_aliases():
    resolver = {"aliases": {"TCRGD": {"TCRGD", "TCRΓΔ"}}}
    index = cl_match.build_cl_index(
        [], go_rows=GO_ROWS, go_map=GO_MAP, resolver=resolver
    )
    assert index["CL:0000798"]["positive"] == {"TCRGD", "TCRΓΔ"}
    assert index["CL:0000798"]["resolver"] is resolver


def test_index_from_args_and_go_inputs(tmp_path, monkeypatch, evidence):
    go_tsv = write_tsv(tmp_path / "go.tsv", list(GO_ROWS[0]), GO_ROWS)
    go_map_path = write_tsv(tmp_path / "map.tsv", cl_go.MAP_COLUMNS, [map_row()])
    monkeypatch.setattr(cl_go.load_go_map, "__defaults__", (go_map_path, evidence))
    rows, go_map = cl_match.go_inputs(go_tsv, go_map_path)
    assert len(rows) == 4 and go_map == {"GO:0042105": {"TCRAB"}}

    monkeypatch.setattr(cl_match, "go_inputs", lambda: (GO_ROWS, GO_MAP))
    args = argparse.Namespace(marker_map=None, term_cache=None, go_complexes=True)
    assert (
        "TCRGD" in cl_match._index_from_args(PRO_ROWS, args)["CL:0000798"]["positive"]
    )
    args.go_complexes = False
    assert "CL:0000798" not in cl_match._index_from_args(PRO_ROWS, args)


def test_evaluate_records_go_inputs(snapshot, monkeypatch):
    for rel in ev.GO_INPUTS.values():
        (snapshot / rel).parent.mkdir(parents=True, exist_ok=True)
        (snapshot / rel).write_text("placeholder\n", encoding="utf-8")
    monkeypatch.setattr(cl_go, "load_inputs", lambda root: (GO_ROWS, GO_MAP))
    data = ev.evaluate(snapshot, benchmark(snapshot))  # GO is on by default
    assert data["config"]["go_complexes"] is True
    assert set(ev.GO_INPUTS.values()) <= set(data["inputs"])
    plain = ev.evaluate(snapshot, benchmark(snapshot), go_complexes=False)
    assert plain["config"]["go_complexes"] is False
    assert not set(ev.GO_INPUTS.values()) & set(plain["inputs"])


def test_evaluate_without_go_files_falls_back(snapshot):
    data = ev.evaluate(snapshot, benchmark(snapshot))
    assert data["config"]["go_complexes"] is False


def test_load_inputs(tmp_path):
    assert cl_go.load_inputs(tmp_path) is None
    loaded = cl_go.load_inputs()
    assert loaded is not None
    rows, go_map = loaded
    assert rows and go_map["GO:0042105"] == {"TCRAB"}


def test_mapping_evidence_counts_go_axioms():
    from soulcap_cl_mapping import mapping_evidence

    entry = {"cl_id": "CL:0000789", "subject_id": "S1"}
    profile = {"Required phenotypic markers": "TCRab+"}
    without = mapping_evidence.assess(entry, profile, [])
    assert not without["matched"]
    with_go = mapping_evidence.assess(entry, profile, [], go=(GO_ROWS, GO_MAP))
    assert with_go["matched"][0]["axioms"][0]["go"] == "GO:0042105"
    assert with_go["status"] == "required_markers_supported"
