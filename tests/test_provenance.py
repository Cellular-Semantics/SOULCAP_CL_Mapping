"""Provenance: CL/PRO versions, mapping provenance columns, evidence extracted_by."""

from __future__ import annotations

import csv
import hashlib
import json

import pytest

from soulcap_cl_mapping import cl_pro
from soulcap_cl_mapping import literature_evidence as le
from soulcap_cl_mapping import mapping_export as se
from soulcap_cl_mapping import registry as r

# --------------------------------------------------------------------------- #
# CL / PRO versions (cl_pro.py)
# --------------------------------------------------------------------------- #
CL_BASE = "http://purl.obolibrary.org/obo/cl/cl-base.owl"
PR_ASSERTED = "http://purl.obolibrary.org/obo/pr/pr-asserted.owl"
VERSION_ROWS = [
    {
        "o": CL_BASE,
        "v": "http://purl.obolibrary.org/obo/cl/releases/2026-06-08/cl-base.owl",
        "i": "2026-06-08",
    },
    {"o": PR_ASSERTED, "v": "http://purl.obolibrary.org/obo/pr/73.1/pr-asserted.owl"},
    {"o": "http://example.org/other.owl", "v": "ignored"},
]
B_CELL = "http://purl.obolibrary.org/obo/CL_0000236"
CD19 = "http://purl.obolibrary.org/obo/PR_000001002"
HAS_PMP = "http://purl.obolibrary.org/obo/RO_0002104"


def _query_fn(version_rows=VERSION_ROWS):
    def query_fn(query: str) -> list[dict]:
        if "owl:versionIRI" in query:
            return version_rows
        if "SELECT DISTINCT ?cell ?r ?pr" in query:
            return [{"cell": B_CELL, "r": HAS_PMP, "pr": CD19}]
        if "?clab" in query:
            return [
                {
                    "cell": B_CELL,
                    "clab": "B cell",
                    "r": HAS_PMP,
                    "rlab": "has plasma membrane part",
                    "pr": CD19,
                }
            ]
        if "?plab" in query:
            return [{"pr": CD19, "label": "CD19 molecule", "rel_syn": "CD19"}]
        return []

    return query_fn


def test_version_query_is_separate_from_marker_queries():
    assert "owl:versionIRI" in cl_pro.VERSION_QUERY
    assert CL_BASE in cl_pro.VERSION_QUERY and PR_ASSERTED in cl_pro.VERSION_QUERY
    for marker_query in (
        cl_pro.RELATIONSHIPS_QUERY,
        cl_pro.ASSERTED_QUERY,
        cl_pro.PR_METADATA_QUERY,
    ):
        assert "versionIRI" not in marker_query


def test_fetch_versions_reads_version_iri_and_info():
    versions = cl_pro.fetch_versions(lambda q: VERSION_ROWS)
    assert versions["cl"]["version_iri"].endswith("releases/2026-06-08/cl-base.owl")
    assert versions["cl"]["version_info"] == "2026-06-08"
    assert versions["pro"]["version_iri"].endswith("/73.1/pr-asserted.owl")
    assert versions["pro"]["version_info"] == "unrecorded"


def test_fetch_versions_unrecorded_when_missing_or_failing(capsys):
    assert cl_pro.fetch_versions(lambda q: [])["cl"]["version_iri"] == "unrecorded"

    def boom(query):
        raise RuntimeError("down")

    versions = cl_pro.fetch_versions(boom)
    assert versions["pro"]["version_iri"] == "unrecorded"
    assert "down" in capsys.readouterr().err


def test_generate_writes_versions_into_header_and_sidecar(tmp_path):
    md_path, tsv_path = cl_pro.generate(
        tmp_path, query_fn=_query_fn(), endpoint="http://x/sparql"
    )
    md = md_path.read_text(encoding="utf-8")
    assert "releases/2026-06-08/cl-base.owl" in md
    assert "/73.1/pr-asserted.owl" in md
    assert "from http://x/sparql" in md
    record = json.loads((tmp_path / cl_pro.PROVENANCE_NAME).read_text("utf-8"))
    assert record["endpoint"] == "http://x/sparql"
    assert record["cl_version"]["version_info"] == "2026-06-08"
    assert record["pro_version"]["version_iri"].endswith("pr-asserted.owl")
    assert set(record["query_sha256"]) >= {"relationships", "asserted", "versions"}
    assert record["tsv_sha256"] == hashlib.sha256(tsv_path.read_bytes()).hexdigest()
    assert cl_pro.load_provenance(tmp_path) == record


def test_load_provenance_absent(tmp_path):
    assert cl_pro.load_provenance(tmp_path) is None


def test_record_versions_only_notes_it_is_retroactive(tmp_path):
    (tmp_path / "cl_pro_relationships.tsv").write_text("cell\n", encoding="utf-8")
    out = cl_pro.record_versions_only(tmp_path, lambda q: VERSION_ROWS)
    record = json.loads(out.read_text(encoding="utf-8"))
    assert "predates the sidecar" in record["note"]
    assert record["cl_version"]["version_info"] == "2026-06-08"


def test_main_record_versions_only(tmp_path, monkeypatch, capsys):
    (tmp_path / "cl_pro_relationships.tsv").write_text("cell\n", encoding="utf-8")
    monkeypatch.setattr(cl_pro, "run_sparql", lambda q, endpoint: VERSION_ROWS)
    assert cl_pro.main(["--reports-dir", str(tmp_path), "--record-versions-only"]) == 0
    assert (tmp_path / cl_pro.PROVENANCE_NAME).exists()
    assert "Wrote" in capsys.readouterr().out


def test_committed_sidecar_matches_committed_table():
    sidecar = cl_pro.load_provenance(cl_pro.DEFAULT_REPORTS_DIR)
    assert sidecar is not None
    tsv = cl_pro.DEFAULT_REPORTS_DIR / "cl_pro_relationships.tsv"
    assert (
        sidecar["tsv_sha256"]
        == hashlib.sha256(tsv.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    )


# --------------------------------------------------------------------------- #
# Mapping provenance columns (registry.py, mapping_export.py)
# --------------------------------------------------------------------------- #
def test_provenance_columns_are_loaded_and_backfilled():
    rows = r.load_mappings()
    assert len(rows) == 80
    assert all(row["mapping_date"] == "2026-07-24" for row in rows)
    for column in r.PROVENANCE_COLUMNS:
        assert column in rows[0]
    # Alex gave his ORCID as the author of all 80 proposals (4 Dec 2026).
    assert all(row["author_id"] == "orcid:0009-0008-6636-5834" for row in rows)
    # Nothing is guessed: these stay blank until a person or tool records them.
    for column in (
        "reviewer_id",
        "mapping_tool",
        "mapping_tool_version",
        "ai_model",
    ):
        assert not any(row[column] for row in rows)


def _write_mapping(path, **extra):
    row = dict(
        subject_id="SOULCAP:SC000001",
        cl_id="CL:0000623",
        cl_label="natural killer cell",
        match_type="Exact",
        subject_label="NK",
    )
    row.update(extra)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(row), delimiter="\t")
        writer.writeheader()
        writer.writerow(row)


def test_old_file_without_provenance_columns_still_loads(tmp_path):
    path = tmp_path / "m.tsv"
    _write_mapping(path)
    (row,) = r.load_mappings(path)
    assert row["mapping_date"] == "" and row["ai_model"] == ""


def test_bad_mapping_date_is_rejected(tmp_path):
    path = tmp_path / "m.tsv"
    _write_mapping(path, mapping_date="4 Dec 2026")
    with pytest.raises(ValueError, match="mapping_date"):
        r.load_mappings(path)


def _entry(**extra):
    return dict(
        subject_id="SOULCAP:SC000001",
        subject_label="NK",
        cl_id="CL:0000623",
        cl_label="natural killer cell",
        match_type="Exact",
        **extra,
    )


def test_provenance_slots_are_exported_only_when_recorded():
    (blank,) = se.build_mapping_rows([_entry()])
    for slot in (
        "mapping_date",
        "author_id",
        "reviewer_id",
        "mapping_tool",
        "mapping_tool_version",
        "other",
    ):
        assert slot not in blank
    (full,) = se.build_mapping_rows(
        [
            _entry(
                mapping_date="2026-07-24",
                author_id="orcid:0000-0000-0000-0000",
                reviewer_id="",
                mapping_tool="soulcap-cl-matching",
                mapping_tool_version="abc1234",
                ai_model="claude-example-1",
            )
        ]
    )
    assert full["mapping_date"] == "2026-07-24"
    assert full["mapping_tool"] == "soulcap-cl-matching"
    assert full["mapping_tool_version"] == "abc1234"
    assert full["other"] == "ai_model=claude-example-1"
    assert "reviewer_id" not in full


def test_provenance_slots_round_trip_through_sssom(tmp_path):
    from sssom.parsers import parse_sssom_table

    rows = se.build_mapping_rows(
        [_entry(mapping_date="2026-07-24", ai_model="claude-example-1")]
    )
    out = tmp_path / "x.sssom.tsv"
    se.write_sssom(out, rows)
    df = parse_sssom_table(out).df
    assert df.loc[0, "mapping_date"] == "2026-07-24"
    assert df.loc[0, "other"] == "ai_model=claude-example-1"


def test_ontology_versions_from_sidecar(tmp_path):
    unrecorded = {"cl": "unrecorded", "pro": "unrecorded"}
    assert se.ontology_versions(tmp_path) == unrecorded
    sidecar = tmp_path / "cl_pro_relationships.provenance.json"
    sidecar.write_text(
        json.dumps({"cl_version": {"version_iri": "cl-iri"}, "pro_version": {}}),
        encoding="utf-8",
    )
    assert se.ontology_versions(tmp_path) == {"cl": "cl-iri", "pro": "unrecorded"}
    sidecar.write_text("{bad", encoding="utf-8")
    assert se.ontology_versions(tmp_path) == unrecorded


# --------------------------------------------------------------------------- #
# Evidence extracted_by (literature_evidence.py)
# --------------------------------------------------------------------------- #
def test_extracted_by_is_the_last_field():
    assert le.FIELDS[-1] == "extracted_by"


def test_read_evidence_backfills_old_files_and_flags_blanks(tmp_path):
    old = tmp_path / "evidence.tsv"
    old.write_text("evidence_id\tquote\nEV00001\tq\n", encoding="utf-8")
    rows = le.read_evidence(old)
    assert rows[0]["extracted_by"] == le.NOT_RECORDED
    assert le.missing_extracted_by(rows) == []
    rows[0]["extracted_by"] = " "
    assert le.missing_extracted_by(rows) == ["EV00001"]


def test_committed_evidence_has_extracted_by_on_every_row():
    rows = le.read_tsv(le.ROOT / "literature" / "evidence.tsv")
    assert rows and le.missing_extracted_by(rows) == []


def test_main_warns_about_blank_extracted_by(tmp_path, capsys):
    lit = tmp_path / "lit"
    lit.mkdir()
    row = {f: "" for f in le.FIELDS}
    row.update(evidence_id="EV00001", cell_type_label="NK cell", marker_token="CD56")
    le.write_tsv(lit / "evidence.tsv", le.FIELDS, [row])
    assert le.main(["views", "--literature", str(lit)]) == 0
    assert "blank extracted_by" in capsys.readouterr().err
