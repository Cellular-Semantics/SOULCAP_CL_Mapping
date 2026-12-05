"""Audit tests use small local snapshots; no live services or private sheet needed."""

import csv
import hashlib
import json
from collections import defaultdict
from datetime import datetime, timezone

import pytest

from soulcap_cl_mapping import audit, registry

NOW = datetime(2026, 9, 10, tzinfo=timezone.utc)


@pytest.mark.parametrize(
    "notes,proteins,genes,expected",
    [
        (
            "generic reagent; not a specific protein",
            [],
            [],
            "documented_nonprotein_or_reagent",
        ),
        ("recognises assembled heterodimer", [], [], "documented_complex_or_family"),
        ("two-gene marker", ["PR:1"], ["A"], "documented_complex_or_family"),
        ("likely parsing artifact", [], [], "source_artifact_needs_review"),
        ("", [], [], "no_pro_mapping"),
        ("", ["PR:1"], [], "no_gene_mapping"),
        ("", ["PR:1", "PR:2"], ["A"], "multiple_proteins_needs_review"),
        ("", ["PR:1"], ["A"], "mapped"),
    ],
)
def test_marker_status_representation(notes, proteins, genes, expected):
    item = {"records": [{"notes": notes}], "pro_ids": proteins, "gene_symbols": genes}
    assert audit.marker_status(item, True)[0] == expected
    assert audit.marker_status(item, False)[0] == "unavailable"


@pytest.mark.parametrize(
    "notes",
    [
        "lipid antigen; not a protein marker",
        "HNK-1 carbohydrate epitope synthesised by B3GAT1",
    ],
)
def test_nonprotein_notes_are_not_unresolved(notes):
    item = {"records": [{"notes": notes}], "pro_ids": [], "gene_symbols": []}
    assert audit.marker_status(item, True)[0] == "documented_nonprotein_or_reagent"


def table(root, name, rows, fields=None):
    path = root / audit.INPUTS[name]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(
            fh,
            fieldnames=fields or list(rows[0]),
            delimiter="," if name in ("source", "markers") else "\t",
        )
        w.writeheader()
        w.writerows(rows)
    return path


@pytest.fixture
def snapshot(tmp_path):
    source = {
        "Abbreviation": "A",
        "Parent": "",
        "WB or PBMC": "WB",
        "Full Name": "A cell",
        "Required exclusion": "",
        "Ideal exclusion": "",
        "Required phenotypic markers": "CD3+",
        "Ideal phenotypic markers": "",
        "OLS CL identifier": "CL:0000001",
    }
    other = {
        **source,
        "Abbreviation": "B",
        "Full Name": "B cell",
        "OLS CL identifier": "",
    }
    table(tmp_path, "source", [source, other])
    entities = [
        {
            "subject_id": sid,
            "Abbreviation": row["Abbreviation"],
            "Parent": "",
            "WB or PBMC": "WB",
            "profile_signature": registry.profile_signature(row),
        }
        for sid, row in zip(["SOULCAP:1", "SOULCAP:2"], [source, other])
    ]
    table(tmp_path, "entities", entities)
    table(
        tmp_path,
        "mappings",
        [
            {
                "subject_id": "SOULCAP:1",
                "cl_id": "CL:0000001",
                "cl_label": "cell",
                "match_type": "Exact",
                "review_status": "needs_review",
                "uncertain": "true",
                "literature_evidence": "",
                "lexical_evidence": "",
                "curator_evidence": "",
                "evidence_source": "reports/candidate_cl_mappings_narrative.md",
            }
        ],
    )
    table(
        tmp_path,
        "axioms",
        [
            {
                "cell": "CL:0000001",
                "cell_label": "cell",
                "sense": "positive",
                "asserted": "True",
                "cd_synonym": "CD3 (exact)",
                "pr": "PR:0000001",
            }
        ],
    )
    table(
        tmp_path,
        "markers",
        [
            {
                "marker_token": "CD3",
                "pro_id": "PR:0000001",
                "gene_symbol": "CD3E",
                "ncbi_gene_id": "",
            }
        ],
    )
    table(
        tmp_path,
        "gaps",
        [
            {
                "soulcap_abbreviation": "A",
                "gap_type": "cl_axiom_gap",
                "status": "open",
                "description": "example",
                "repo_issue": "https://example.org/issue/1",
            },
            {
                "soulcap_abbreviation": "A / B",
                "gap_type": "cl_axiom_gap",
                "status": "open",
                "description": "family",
                "repo_issue": "",
            },
        ],
    )
    table(tmp_path, "agreement", [{"abbreviation": "A", "agreement": "yes"}])
    table(
        tmp_path,
        "species",
        [{"cl_id": "CL:0000001", "pr_id": "PR:0000001", "species_support": "human"}],
    )
    (tmp_path / audit.INPUTS["ontology_report"]).write_text(
        "Generated 2026-06-29 from local snapshot."
    )
    (tmp_path / audit.INPUTS["narrative"]).write_text("Legacy evidence.")
    return tmp_path


def codes(data):
    return {f["code"] for f in data["findings"]}


def test_distinct_entity_counts_and_reverse_view(snapshot):
    rows = registry.read_table(snapshot / audit.INPUTS["mappings"])
    rows += [{**rows[0], "cl_id": "CL:0000002"}, {**rows[0], "subject_id": "SOULCAP:2"}]
    table(snapshot, "mappings", rows)
    data = audit.build_audit(snapshot, NOW)
    assert data["summary"]["source_rows"] == 2
    assert data["summary"]["mapping_records"] == 3
    assert data["summary"]["source_entities_with_proposals"] == 2
    assert data["summary"]["source_entities_without_proposals"] == 0
    assert len(data["cl_terms"][0]["subject_ids"]) == 2
    assert data["provenance"]["ontology_age_days"] == 73
    assert data["provenance"]["upstream_checked"] is False
    assert data["provenance"]["agreement"] == "historical_without_ids"


def test_missing_required_data_is_unavailable_not_zero(snapshot):
    (snapshot / audit.INPUTS["source"]).unlink()
    data = audit.build_audit(snapshot, NOW)
    assert data["summary"]["source_rows"] is None
    assert data["summary"]["source_entities_without_proposals"] is None
    assert "input_missing" in codes(data)
    assert "mapping_without_source" in codes(data)


@pytest.mark.parametrize(
    "content",
    [
        "wrong,header\nvalue,value\n",
        "Abbreviation,Required exclusion,Ideal exclusion,Required phenotypic markers,Ideal phenotypic markers\nA\n",
        "Abbreviation,Required exclusion,Ideal exclusion,Required phenotypic markers,Ideal phenotypic markers\nA,,,,,extra\n",
    ],
)
def test_damaged_source_does_not_crash(snapshot, content):
    (snapshot / audit.INPUTS["source"]).write_text(content)
    data = audit.build_audit(snapshot, NOW)
    assert "input_invalid" in codes(data)
    assert data["summary"]["source_rows"] is None


def test_ambiguous_registry_identity_withholds_mapping_evidence(snapshot):
    entities = registry.read_table(snapshot / audit.INPUTS["entities"])
    table(snapshot, "entities", entities + [entities[0]])
    data = audit.build_audit(snapshot, NOW)
    assert {
        "duplicate_entity_id",
        "unresolved_identity",
        "mapping_without_source",
    } <= codes(data)
    assert data["sources"][0]["subject_id"].startswith("unresolved:")


def test_duplicate_source_rows_never_overwrite_each_other(snapshot):
    with (snapshot / audit.INPUTS["source"]).open() as fh:
        rows = list(csv.DictReader(fh))
    table(snapshot, "source", rows + [rows[0]])
    data = audit.build_audit(snapshot, NOW)
    assert data["summary"]["source_rows"] == 3
    assert data["summary"]["source_entities_with_proposals"] == 1
    assert data["mappings"][0]["evidence"]["status"] == "ambiguous_source"
    assert "duplicate_source_identity" in codes(data)
    assert data["gaps"][0]["association"] == "ambiguous"


def test_duplicate_abbreviations_resolve_using_profile_signature(snapshot):
    with (snapshot / audit.INPUTS["source"]).open() as fh:
        sources = list(csv.DictReader(fh))
    sources[1]["Abbreviation"] = "A"
    sources[1]["Required phenotypic markers"] = "CD4+"
    table(snapshot, "source", sources)
    entities = registry.read_table(snapshot / audit.INPUTS["entities"])
    entities[1].update(
        Abbreviation="A", profile_signature=registry.profile_signature(sources[1])
    )
    table(snapshot, "entities", entities)
    data = audit.build_audit(snapshot, NOW)
    assert [s["subject_id"] for s in data["sources"]] == ["SOULCAP:1", "SOULCAP:2"]


def test_invalid_profile_and_profile_drift_are_reported(snapshot):
    with (snapshot / audit.INPUTS["source"]).open() as fh:
        rows = list(csv.DictReader(fh))
    rows[0]["Required phenotypic markers"] = "CD3+ ("
    table(snapshot, "source", rows)
    data = audit.build_audit(snapshot, NOW)
    assert {"invalid_profile", "profile_changed"} <= codes(data)
    assert data["mappings"][0]["evidence"]["status"] == "invalid_profile"
    assert data["summary"]["invalid_marker_cells"] == 1


def test_conflicts_sheet_disagreement_and_missing_axioms(snapshot):
    mappings = registry.read_table(snapshot / audit.INPUTS["mappings"])
    mappings[0]["cl_id"] = "CL:0000002"
    table(snapshot, "mappings", mappings)
    table(
        snapshot,
        "axioms",
        [
            {
                "cell": "CL:0000002",
                "cell_label": "cell",
                "sense": "negative",
                "asserted": "True",
                "cd_synonym": "CD3 (exact)",
            }
        ],
    )
    data = audit.build_audit(snapshot, NOW)
    assert {"marker_contradiction", "sheet_disagreement"} <= codes(data)
    (snapshot / audit.INPUTS["axioms"]).unlink()
    assert (
        audit.build_audit(snapshot, NOW)["mappings"][0]["evidence"]["status"]
        == "unavailable_axioms"
    )


def test_invalid_duplicate_and_unknown_mapping_records(snapshot):
    rows = registry.read_table(snapshot / audit.INPUTS["mappings"])
    table(
        snapshot,
        "mappings",
        rows
        + rows
        + [{**rows[0], "subject_id": "unknown", "cl_id": "bad", "match_type": "Wrong"}],
    )
    data = audit.build_audit(snapshot, NOW)
    assert {"duplicate_mapping", "invalid_mapping", "unknown_mapping_subject"} <= codes(
        data
    )


def test_gap_family_associations_stay_explicit(snapshot):
    data = audit.build_audit(snapshot, NOW)
    assert data["gaps"][0]["subject_ids"] == ["SOULCAP:1"]
    assert data["gaps"][1]["association"] == "family_or_unresolved"
    assert data["gaps"][1]["subject_ids"] == []


def test_multiple_proteins_and_unmapped_marker_usage(snapshot):
    table(
        snapshot,
        "markers",
        [
            {"marker_token": "CD3", "pro_id": "PR:1", "gene_symbol": ""},
            {"marker_token": "CD3", "pro_id": "PR:2", "gene_symbol": ""},
            {"marker_token": "X", "pro_id": "", "gene_symbol": ""},
        ],
    )
    data = audit.build_audit(snapshot, NOW)
    assert data["markers"][0]["pro_ids"] == ["PR:1", "PR:2"]
    assert data["markers"][0]["affected_subjects"] == ["SOULCAP:1", "SOULCAP:2"]
    assert data["markers"][1]["status"] == "no_pro_mapping"
    (snapshot / audit.INPUTS["markers"]).unlink()
    assert audit.build_audit(snapshot, NOW)["markers"][0]["status"] == "unavailable"


def save_manifest(root):
    values = {
        audit.INPUTS[k].replace("/", "\\"): hashlib.sha256(
            (root / audit.INPUTS[k]).read_bytes()
        ).hexdigest()
        for k in ("source", "entities", "mappings", "axioms")
    }
    (root / audit.INPUTS["manifest"]).write_text(json.dumps(values))


def test_export_hashes_and_evidence_drift(snapshot):
    save_manifest(snapshot)
    evidence = audit.build_audit(snapshot, NOW)["mappings"][0]["evidence"]
    exported = {
        "subject_id": "SOULCAP:1",
        "object_id": "CL:0000001",
        "predicate_id": "skos:exactMatch",
        "comment": json.dumps({"marker_evidence": evidence}),
    }
    table(snapshot, "export", [exported])
    data = audit.build_audit(snapshot, NOW)
    assert (
        data["provenance"]["export_inputs"]
        == data["provenance"]["export_decisions"]
        == data["provenance"]["export_evidence"]
        == "match"
    )
    table(
        snapshot,
        "export",
        [{**exported, "comment": "broken JSON", "object_id": "CL:0000002"}],
    )
    assert {"export_decision_drift", "export_evidence_drift"} <= codes(
        audit.build_audit(snapshot, NOW)
    )
    with (snapshot / audit.INPUTS["mappings"]).open("a") as fh:
        fh.write("\n")
    assert audit.build_audit(snapshot, NOW)["provenance"]["export_inputs"] == "changed"


@pytest.mark.parametrize(
    "content", ["[]", "{}", "not json", '{"../../private": "hash"}']
)
def test_bad_manifest_cannot_read_unlisted_files(snapshot, content):
    (snapshot / audit.INPUTS["manifest"]).write_text(content)
    assert audit.build_audit(snapshot, NOW)["provenance"]["export_inputs"] != "match"


def test_bad_snapshot_date_is_not_assumed(snapshot):
    (snapshot / audit.INPUTS["ontology_report"]).write_text("Generated 2026-99-99")
    assert "invalid_snapshot_date" in codes(audit.build_audit(snapshot, NOW))


def test_html_payload_is_safe_and_recoverable(snapshot):
    data = audit.build_audit(snapshot, NOW)
    attack = '</script><script>alert("x")</script>&'
    data["sources"][0]["label"] = attack
    html = audit.render_html(data)
    assert attack not in html
    encoded = html.split('<script id="audit-data" type="application/json">')[1].split(
        "</script>"
    )[0]
    assert json.loads(encoded)["sources"][0]["label"] == attack
    assert "innerHTML" not in html


def test_links_and_cli_are_read_only(snapshot, tmp_path):
    original = {p: p.read_bytes() for p in snapshot.rglob("*") if p.is_file()}
    out = tmp_path / "output"
    assert audit.main(["--root", str(snapshot), "--out-dir", str(out)]) == 0
    assert {p: p.read_bytes() for p in original} == original
    data = json.loads((out / "audit_data.json").read_text(encoding="utf-8"))
    assert data["gaps"][0]["evidence_links"][0]["href"] == "https://example.org/issue/1"
    assert data["mappings"][0]["evidence_links"]
    assert (out / "audit_dashboard.html").exists()
    assert (out / "audit_summary.md").exists()
    (snapshot / audit.INPUTS["source"]).unlink()
    assert audit.main(["--root", str(snapshot), "--out-dir", str(out), "--strict"]) == 1


def test_unsafe_reference_is_not_a_link(snapshot):
    data = audit.build_audit(snapshot, NOW)
    data["mappings"][0]["evidence_source"] = (
        "javascript:alert(1); reports/../../private.txt"
    )
    audit.add_links(data, snapshot, snapshot / "reports")
    assert data["mappings"][0]["evidence_links"] == []


def test_species_statuses_keep_contradicted_apart_from_not_applicable(snapshot):
    fields = [
        "cl_id",
        "cl_label",
        "pr_id",
        "pr_label",
        "species_support",
        "species_scope",
        "human_status",
        "mouse_status",
    ]
    table(
        snapshot,
        "species",
        [
            # human-only marker, mouse side blank -> derived not_applicable
            dict(
                cl_id="CL:1",
                cl_label="natural killer cell",
                pr_id="PR:000001024",
                pr_label="NCAM1",
                species_support="",
                species_scope="",
                human_status="supported",
                mouse_status="",
            ),
            dict(
                cl_id="CL:2",
                cl_label="NK cell, human",
                pr_id="PR:000002015",
                pr_label="DRA",
                species_support="human",
                species_scope="",
                human_status="contradicted",
                mouse_status="not_applicable",
            ),
            dict(
                cl_id="CL:3",
                cl_label="NK cell",
                pr_id="PR:9",
                pr_label="x",
                species_support="",
                species_scope="human",
                human_status="supported",
                mouse_status="no_evidence_found",
            ),
            dict(
                cl_id="CL:4",
                cl_label="NK cell",
                pr_id="PR:8",
                pr_label="x",
                species_support="",
                species_scope="",
                human_status="maybe",
                mouse_status="",
            ),
        ],
        fields,
    )
    data = audit.build_audit(snapshot, NOW)
    rows = {r["cl_id"]: r for r in data["species_support"]}
    assert rows["CL:1"]["mouse_status"] == "not_applicable"
    assert rows["CL:1"]["mouse_status_basis"].startswith("derived: human-only marker")
    assert rows["CL:1"]["species_scope"] == "human"
    assert rows["CL:3"]["species_scope"] == "human"  # recorded scope is kept
    assert rows["CL:4"]["mouse_status"] == "not_assessed"
    by_code = defaultdict(set)
    for f in data["findings"]:
        by_code[f["code"]].add(f["subject"])
    assert by_code["species_marker_contradicted"] == {"CL:2 / PR:000002015"}
    assert by_code["unknown_species_status"] == {"CL:4 / PR:8"}
    summary = data["summary"]
    assert summary["species_human_statuses"] == {
        "supported": 2,
        "contradicted": 1,
        "maybe": 1,
    }
    assert summary["species_mouse_statuses"] == {
        "not_applicable": 2,
        "no_evidence_found": 1,
        "not_assessed": 1,
    }
    assert "no_evidence_found" in audit.render_summary(data)


def test_missing_species_table_reports_unavailable(snapshot):
    (snapshot / audit.INPUTS["species"]).unlink()
    data = audit.build_audit(snapshot, NOW)
    assert data["summary"]["species_human_statuses"] is None
    assert data["species_support"] == []


def test_manifest_metadata_blocks_are_not_treated_as_paths(snapshot):
    save_manifest(snapshot)
    path = snapshot / audit.INPUTS["manifest"]
    values = json.loads(path.read_text())
    values["ontology_versions"] = {"cl": "unrecorded", "pro": "unrecorded"}
    path.write_text(json.dumps(values))
    data = audit.build_audit(snapshot, NOW)
    assert data["provenance"]["export_inputs"] == "match"


def test_deterministic_mode_drops_clock_and_mtime(snapshot, monkeypatch):
    monkeypatch.delenv("SOURCE_DATE_EPOCH", raising=False)
    monkeypatch.setenv("SOULCAP_DETERMINISTIC", "1")
    data = audit.build_audit(snapshot, NOW)
    assert data["generated_utc"] == "not recorded (deterministic rebuild)"
    assert data["provenance"]["ontology_age_days"] is None
    assert all("modified_utc" not in item for item in data["inputs"])
    monkeypatch.delenv("SOULCAP_DETERMINISTIC")
    data = audit.build_audit(snapshot, NOW)
    assert data["generated_utc"] == NOW.isoformat()
    assert any("modified_utc" in item for item in data["inputs"])


def test_cited_literature_evidence_must_be_verified(snapshot):
    rows = registry.read_table(snapshot / audit.INPUTS["mappings"])
    evidence = [
        {
            "evidence_id": "EV1",
            "verified": "yes",
            "supports_or_contradicts": "supports",
        },
        {"evidence_id": "EV2", "verified": "no", "supports_or_contradicts": "supports"},
        {
            "evidence_id": "EV3",
            "verified": "yes",
            "supports_or_contradicts": "qualifies",
        },
    ]
    table(snapshot, "evidence", evidence)
    for cited, expected, absent in (
        ("EV1", set(), {"literature_evidence_unverified", "literature_only_qualifies"}),
        ("EV1|EV9", {"literature_evidence_unverified"}, set()),
        ("EV2", {"literature_evidence_unverified"}, set()),
        ("EV3", {"literature_only_qualifies"}, {"literature_evidence_unverified"}),
        ("EV1|EV3", set(), {"literature_only_qualifies"}),
    ):
        table(snapshot, "mappings", [{**rows[0], "literature_evidence": cited}])
        found = codes(audit.build_audit(snapshot, NOW))
        assert expected <= found, cited
        assert not (absent & found), cited
