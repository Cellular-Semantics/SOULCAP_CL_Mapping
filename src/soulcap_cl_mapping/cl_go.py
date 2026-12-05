"""CL → GO marker axioms, and the map from SOULCAP tokens to GO complexes.

CL models some flow cytometry markers as GO protein complexes rather than PRO
proteins: the alpha-beta and gamma-delta T cell receptor complexes and the
immunoglobulin complexes (IgD, IgM, ...), with the same marker relations it
uses for PRO terms (has plasma membrane part, lacks_plasma_membrane_part,
has high/low plasma membrane amount). ``reports/cl_pro_relationships.tsv``
only holds PRO targets, so the matcher never saw these axioms.

``soulcap-cl-go`` queries Ubergraph for them and writes a separate table,
``reports/cl_go_relationships.tsv``, plus a provenance sidecar with the CL and
GO versions. The PRO table is not touched.

``marker_mappings/marker_go_complexes.tsv`` says which SOULCAP token stands for
which GO complex. The tokens stay ``withhold`` in ``marker_resolution.tsv``
(no single PRO protein stands for them); the GO map is how they match. It was
trialled on 4 Dec 2026 and approved by Alex the same day (item F9), and is on
by default in ``soulcap-match``, ``soulcap-evaluate``, ``soulcap-audit``,
``soulcap-sssom`` and ``soulcap-resolved`` (``--no-go-complexes`` turns it off
in the first two). Every row must cite verified rows of
``literature/evidence.tsv``; :func:`load_go_map` refuses one that doesn't.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

from soulcap_cl_mapping import cl_pro, repro
from soulcap_cl_mapping.cl_pro import QueryFn, curie, run_sparql, sense_of

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_REPORTS_DIR = REPO_ROOT / "reports"
DEFAULT_GO_TSV = DEFAULT_REPORTS_DIR / "cl_go_relationships.tsv"
DEFAULT_GO_MAP = REPO_ROOT / "marker_mappings" / "marker_go_complexes.tsv"
DEFAULT_EVIDENCE = REPO_ROOT / "literature" / "evidence.tsv"
PROVENANCE_NAME = "cl_go_relationships.provenance.json"

GO_RELATIONSHIPS_QUERY = (
    cl_pro._PREFIXES
    + f"""
SELECT DISTINCT ?cell ?clab ?r ?rlab ?go ?golab WHERE {{
  VALUES ?r {{ {cl_pro._MARKER_VALUES} }}
  ?go rdfs:isDefinedBy obo:go.owl .
  ?cell rdfs:isDefinedBy obo:cl.owl .
  GRAPH <http://reasoner.renci.org/redundant> {{ ?cell ?r ?go }}
  OPTIONAL {{ ?cell rdfs:label ?clab }}
  OPTIONAL {{ ?r rdfs:label ?rlab }}
  OPTIONAL {{ ?go rdfs:label ?golab }}
}}
"""
)

GO_ASSERTED_QUERY = (
    cl_pro._PREFIXES
    + """
SELECT DISTINCT ?cell ?r ?go WHERE {
  ?go rdfs:isDefinedBy obo:go.owl .
  ?cell rdfs:isDefinedBy obo:cl.owl .
  GRAPH <http://reasoner.renci.org/nonredundant> { ?cell ?r ?go }
}
"""
)

VERSION_ONTOLOGIES = {
    "cl": "http://purl.obolibrary.org/obo/cl/cl-base.owl",
    "go": "http://purl.obolibrary.org/obo/go/go-base.owl",
}
VERSION_QUERY = (
    "PREFIX owl: <http://www.w3.org/2002/07/owl#>\n"
    "SELECT DISTINCT ?o ?v ?i WHERE {\n"
    "  VALUES ?o { "
    + " ".join(f"<{iri}>" for iri in VERSION_ONTOLOGIES.values())
    + " }\n"
    "  GRAPH ?g { ?o a owl:Ontology .\n"
    "    OPTIONAL { ?o owl:versionIRI ?v }\n"
    "    OPTIONAL { ?o owl:versionInfo ?i } }\n"
    "}\n"
)
QUERIES = {
    "go_relationships": GO_RELATIONSHIPS_QUERY,
    "go_asserted": GO_ASSERTED_QUERY,
    "subproperty": cl_pro.SUBPROPERTY_QUERY,
    "versions": VERSION_QUERY,
}

TSV_COLUMNS = [
    "cell",
    "cell_label",
    "relation",
    "relation_label",
    "sense",
    "asserted",
    "go",
    "go_label",
]
MAP_COLUMNS = [
    "marker_token",
    "go_id",
    "go_label",
    "status",
    "evidence_ids",
    "rationale",
]
MAP_STATUSES = {"trial", "approved"}


# --------------------------------------------------------------------------- #
# Ubergraph
# --------------------------------------------------------------------------- #
def fetch_go_relationships(query_fn: QueryFn = run_sparql) -> list[dict]:
    """Return CL → GO marker edges (inferred), flagged asserted vs inferred-only.

    Mirrors :func:`cl_pro.fetch_relationships`: edges are kept only for GO terms
    directly asserted as a marker on some cell (so the GO hierarchy's
    generalisations such as ``protein-containing complex`` drop out), one label
    per entity, and a relation is dropped when a more specific marker relation
    holds for the same (cell, GO term).
    """
    asserted_rows = query_fn(GO_ASSERTED_QUERY)
    asserted = {(r["cell"], r["r"], r["go"]) for r in asserted_rows}
    asserted_gos = {r["go"] for r in asserted_rows}
    ancestors = cl_pro.fetch_relation_ancestors(query_fn)

    labels: dict[str, str] = {}
    edges: dict[tuple[str, str, str], dict] = {}
    relations_by_pair: dict[tuple[str, str], set[str]] = defaultdict(set)
    for row in query_fn(GO_RELATIONSHIPS_QUERY):
        cell, relation, go = row["cell"], row["r"], row["go"]
        if go not in asserted_gos:
            continue
        for iri, key in ((cell, "clab"), (relation, "rlab"), (go, "golab")):
            if row.get(key):
                # Several labels (e.g. mid-rename): keep the same one every run.
                labels[iri] = min(labels.get(iri, row[key]), row[key])
        relations_by_pair[(cell, go)].add(relation)
        edges.setdefault(
            (cell, relation, go),
            {
                "cell": cell,
                "relation": relation,
                "sense": sense_of(relation),
                "go": go,
                "asserted": (cell, relation, go) in asserted,
            },
        )

    rels = []
    for (cell, relation, go), edge in edges.items():
        if any(relation in ancestors.get(o, ()) for o in relations_by_pair[(cell, go)]):
            continue
        edge["cell_label"] = labels.get(cell, "")
        edge["relation_label"] = labels.get(relation, curie(relation))
        edge["go_label"] = labels.get(go, "")
        rels.append(edge)
    return rels


def fetch_versions(query_fn: QueryFn = run_sparql) -> dict[str, dict[str, str]]:
    """CL and GO versions as loaded in Ubergraph; ``unrecorded`` when absent."""
    out = {
        key: {
            "ontology_iri": iri,
            "version_iri": cl_pro.UNRECORDED,
            "version_info": cl_pro.UNRECORDED,
        }
        for key, iri in VERSION_ONTOLOGIES.items()
    }
    try:
        rows = query_fn(VERSION_QUERY)
    except Exception as exc:  # noqa: BLE001 - provenance must not block the data
        print(f"warning: could not read ontology versions: {exc}", file=sys.stderr)
        return out
    by_iri = {iri: key for key, iri in VERSION_ONTOLOGIES.items()}
    for row in sorted(rows, key=lambda r: (r.get("o", ""), r.get("v", ""))):
        key = by_iri.get(row.get("o", ""))
        if key is None:
            continue
        if row.get("v"):
            out[key]["version_iri"] = row["v"]
        if row.get("i"):
            out[key]["version_info"] = row["i"]
    return out


def render_tsv(rels: list[dict]) -> str:
    """One row per (cell, relation, GO term), sorted for stable diffs."""
    out = ["\t".join(TSV_COLUMNS)]
    for r in sorted(
        rels, key=lambda r: (r["cell"], r["sense"], r["go"], r["relation"])
    ):
        row = [
            curie(r["cell"]),
            r["cell_label"],
            curie(r["relation"]),
            r["relation_label"],
            r["sense"],
            str(r["asserted"]),
            curie(r["go"]),
            r["go_label"],
        ]
        out.append("\t".join(cl_pro._clean_tsv(v) for v in row))
    return "\n".join(out) + "\n"


def build_provenance(
    tsv_path: Path,
    versions: dict[str, dict[str, str]],
    endpoint: str = cl_pro.ENDPOINT,
    query_date: str | None = None,
) -> dict:
    record: dict[str, Any] = {
        "endpoint": endpoint,
        "query_date": query_date or repro.generated_date(),
        "cl_version": versions["cl"],
        "go_version": versions["go"],
        "query_sha256": {
            name: repro.sha256_text(text) for name, text in sorted(QUERIES.items())
        },
        "tsv": tsv_path.name,
        "tsv_sha256": repro.sha256_file(tsv_path),
    }
    return record


def generate(
    reports_dir: Path = DEFAULT_REPORTS_DIR,
    query_fn: QueryFn = run_sparql,
    endpoint: str = cl_pro.ENDPOINT,
) -> Path:
    """Fetch the CL → GO marker axioms and write the TSV and its sidecar."""
    reports_dir.mkdir(parents=True, exist_ok=True)
    rels = fetch_go_relationships(query_fn)
    versions = fetch_versions(query_fn)
    tsv_path = reports_dir / DEFAULT_GO_TSV.name
    tsv_path.write_text(render_tsv(rels), encoding="utf-8", newline="\n")
    cl_pro.write_provenance(
        reports_dir / PROVENANCE_NAME, build_provenance(tsv_path, versions, endpoint)
    )
    print(
        f"Wrote {tsv_path.name}: {len({r['cell'] for r in rels})} cell types, "
        f"{len(rels)} edges, {len({r['go'] for r in rels})} GO terms "
        f"(CL {versions['cl']['version_info']}, GO {versions['go']['version_info']})."
    )
    return tsv_path


# --------------------------------------------------------------------------- #
# Token → GO complex map
# --------------------------------------------------------------------------- #
def _read_tsv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        return list(reader.fieldnames or []), list(reader)


def load_go_map(
    path: Path = DEFAULT_GO_MAP, evidence: Path | None = DEFAULT_EVIDENCE
) -> dict[str, set[str]]:
    """Return ``{GO CURIE: {TOKEN, ...}}`` from the token map, after checks.

    Each row needs a GO CURIE, a status in :data:`MAP_STATUSES`, a rationale
    and at least one ``evidence_id``. When *evidence* is given, every cited
    ``evidence_id`` must exist there with ``verified = yes`` (an exact match to
    the paper's full text) and the row's token as its ``marker_token``.
    """
    fields, rows = _read_tsv(path)
    if fields != MAP_COLUMNS:
        raise ValueError(f"{path.name}: expected columns {MAP_COLUMNS}")
    verified: dict[str, str] = {}
    if evidence is not None:
        _, ev_rows = _read_tsv(evidence)
        verified = {
            r["evidence_id"]: r["marker_token"].upper()
            for r in ev_rows
            if r.get("verified") == "yes" and not r.get("superseded_by")
        }
    out: dict[str, set[str]] = defaultdict(set)
    seen: set[tuple[str, str]] = set()
    for row in rows:
        token = row["marker_token"].strip().upper()
        go_id = row["go_id"].strip()
        if not token or not re.fullmatch(r"GO:\d{7}", go_id):
            raise ValueError(f"{path.name}: bad token or GO ID in row {row}")
        if (token, go_id) in seen:
            raise ValueError(f"{path.name}: duplicate row {token} {go_id}")
        seen.add((token, go_id))
        if row["status"] not in MAP_STATUSES or not row["rationale"].strip():
            raise ValueError(f"{path.name}: {token} needs a valid status and rationale")
        ids = [i.strip() for i in row["evidence_ids"].split("|") if i.strip()]
        if not ids:
            raise ValueError(f"{path.name}: {token} cites no evidence")
        if evidence is not None:
            bad = [i for i in ids if verified.get(i) != token]
            if bad:
                raise ValueError(
                    f"{path.name}: {token} cites evidence that is missing, not "
                    f"verified, or for another marker: {', '.join(bad)}"
                )
        out[go_id].add(token)
    return dict(out)


def load_inputs(
    root: Path = REPO_ROOT,
) -> tuple[list[dict[str, str]], dict[str, set[str]]] | None:
    """Return the GO axiom rows and the checked token map under *root*.

    ``None`` when the GO table, the map or ``literature/evidence.tsv`` is
    missing there (e.g. a test fixture root), so callers fall back to PRO
    axioms only. A map that exists but fails its checks still raises.
    """
    paths = [
        root / p.relative_to(REPO_ROOT)
        for p in (DEFAULT_GO_TSV, DEFAULT_GO_MAP, DEFAULT_EVIDENCE)
    ]
    if not all(p.is_file() for p in paths):
        return None
    return _read_tsv(paths[0])[1], load_go_map(paths[1], paths[2])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="soulcap-cl-go", description=__doc__.splitlines()[0]
    )
    parser.add_argument("--endpoint", default=cl_pro.ENDPOINT)
    parser.add_argument("--reports-dir", type=Path, default=DEFAULT_REPORTS_DIR)
    parser.add_argument(
        "--check-map",
        action="store_true",
        help="Only validate marker_mappings/marker_go_complexes.tsv against "
        "literature/evidence.tsv (offline).",
    )
    args = parser.parse_args(argv)
    try:
        if args.check_map:
            go_map = load_go_map()
            print(f"OK: {sum(len(t) for t in go_map.values())} token -> GO mappings.")
            return 0

        def query_fn(query: str) -> list[dict[str, str]]:
            return run_sparql(query, endpoint=args.endpoint)

        generate(args.reports_dir, query_fn, args.endpoint)
    except Exception as exc:  # noqa: BLE001 - clean CLI error
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
