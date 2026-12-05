"""Document the existing CL → PR (Cell Ontology → PRO) marker relationships.

The Cell Ontology already defines many cell types in terms of their protein
markers via logical axioms (``has plasma membrane part``, ``lacks_plasma_
membrane_part``, ``has high/low plasma membrane amount``, ``expresses`` …).
The `Ubergraph <https://ubergraph.apps.renci.org/sparql>`_ endpoint flattens
those inferred existential restrictions and subclass axioms into simple triples,
which makes it a convenient source for a CL↔SOULCAP mapping reference.

This module queries Ubergraph and writes two regenerable artifacts under
``reports/``:

* ``cl_pro_relationships.md``  — human-readable, CL-centric: each cell type with
  its PR markers grouped by sense (positive / negative / high / low / other),
  annotated with CD synonyms and UniProt IDs, marking inferred-only edges.
* ``cl_pro_relationships.tsv`` — one row per (cell, relation, PR) for diffing
  across CL / PRO releases.
* ``cl_pro_relationships.provenance.json`` — sidecar recording the endpoint, the
  query date, the CL and PRO versions Ubergraph had loaded, the SHA-256 of
  every query text and of the TSV.

Network access is isolated in :func:`run_sparql`; every other function is pure
and takes an injectable ``query_fn`` so tests never touch the endpoint.

Usage::

    soulcap-cl-pro                       # regenerate both reports
    soulcap-cl-pro --reports-dir other/  # write elsewhere
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Callable

import certifi
from SPARQLWrapper import JSON, SPARQLWrapper

from soulcap_cl_mapping import repro

ENDPOINT = "https://ubergraph.apps.renci.org/sparql"

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_REPORTS_DIR = REPO_ROOT / "reports"

OBO = "http://purl.obolibrary.org/obo/"

# PR terms that are too generic to be useful markers and are excluded from the
# report even when asserted on a cell (e.g. the root ``protein`` class, which
# appears as "lacks plasma membrane part protein" etc.).
EXCLUDED_PRS = {f"{OBO}PR_000000001"}  # protein

# NCBITaxon IDs we care about for species-specific markers / UniProt mining.
TAXA = {
    f"{OBO}NCBITaxon_10090": "mouse",
    f"{OBO}NCBITaxon_9606": "human",
}

# Sense buckets for the CL → PR relations, keyed by relation IRI. These map the
# CL/RO marker relations onto SOULCAP's positive/negative/high/low axis.
POSITIVE = "positive"
NEGATIVE = "negative"
HIGH = "high"
LOW = "low"
OTHER = "other"

RELATION_SENSE = {
    f"{OBO}RO_0002104": POSITIVE,  # has plasma membrane part
    f"{OBO}RO_0002292": POSITIVE,  # expresses
    f"{OBO}BFO_0000051": POSITIVE,  # has part
    f"{OBO}CL_4030046": NEGATIVE,  # lacks_plasma_membrane_part
    f"{OBO}CL_4030045": NEGATIVE,  # lacks_part
    f"{OBO}RO_0015015": HIGH,  # has high plasma membrane amount
    f"{OBO}RO_0015016": LOW,  # has low plasma membrane amount
}

# Order sections appear in the markdown report.
SENSE_ORDER = [POSITIVE, HIGH, LOW, NEGATIVE, OTHER]
SENSE_HEADING = {
    POSITIVE: "Positive (marker present)",
    HIGH: "High / bright",
    LOW: "Low / dim",
    NEGATIVE: "Negative (marker absent)",
    OTHER: "Other relations",
}

QueryFn = Callable[[str], list[dict[str, str]]]


# --------------------------------------------------------------------------- #
# SPARQL primitive (the only network-touching code)
# --------------------------------------------------------------------------- #
def run_sparql(
    query: str, endpoint: str = ENDPOINT, timeout: int = 120
) -> list[dict[str, str]]:
    """Run a SPARQL SELECT and return its bindings as flat ``{var: value}`` dicts.

    Uses :class:`SPARQLWrapper.SPARQLWrapper` for content negotiation and JSON
    parsing; the per-binding type/datatype envelope is dropped, keeping only the
    string value of each variable.
    """
    # SPARQLWrapper queries via urllib, whose default SSL context may lack a CA
    # bundle (e.g. on macOS framework Python). Point it at certifi's bundle.
    os.environ.setdefault("SSL_CERT_FILE", certifi.where())
    wrapper = SPARQLWrapper(endpoint)
    wrapper.setReturnFormat(JSON)
    wrapper.setTimeout(timeout)
    wrapper.setMethod("POST")
    wrapper.setQuery(query)
    result: dict[str, Any] = wrapper.query().convert()  # type: ignore[assignment]
    rows: list[dict[str, str]] = []
    for binding in result["results"]["bindings"]:
        rows.append({var: cell["value"] for var, cell in binding.items()})
    return rows


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
_CURIE_PREFIXES = {
    f"{OBO}CL_": "CL:",
    f"{OBO}PR_": "PR:",
    f"{OBO}NCBITaxon_": "NCBITaxon:",
    f"{OBO}RO_": "RO:",
    f"{OBO}BFO_": "BFO:",
    f"{OBO}GO_": "GO:",
}


def curie(uri: str) -> str:
    """Compact an OBO/known IRI to a CURIE; pass other values through unchanged."""
    for full, short in _CURIE_PREFIXES.items():
        if uri.startswith(full):
            return short + uri[len(full) :]
    return uri


def sense_of(relation_iri: str) -> str:
    """Classify a CL → PR relation IRI into a SOULCAP marker sense."""
    return RELATION_SENSE.get(relation_iri, OTHER)


# A CD ("cluster of differentiation") token: CD or CDw, a number, and an
# optional short alphanumeric suffix (CD3, CD8a, CD45RA, CDw199).
_CD_RE = re.compile(r"\bCDw?\d+[A-Za-z0-9]{0,4}\b")

# Synonym scopes searched for CD names, in order of preference. ``label`` is the
# entity's own rdfs:label; the rest are the oboInOwl synonym scopes.
CD_SOURCE_ORDER = ["label", "exact", "related", "narrow", "broad"]


def find_cd_synonyms(meta_entry: dict) -> list[tuple[str, str]]:
    """Return ``(cd_token, source_scope)`` pairs found across a PR's names.

    Scans the label and every synonym scope for CD tokens. Each distinct token
    is reported once, attributed to the first scope (per :data:`CD_SOURCE_ORDER`)
    it appears in — so a CD id is found wherever PRO happens to record it, not
    only in related synonyms.
    """
    found: dict[str, str] = {}
    for scope in CD_SOURCE_ORDER:
        values = (
            [meta_entry.get("label", "")]
            if scope == "label"
            else meta_entry.get(scope, [])
        )
        for value in values:
            for token in _CD_RE.findall(value or ""):
                found.setdefault(token, scope)
    return sorted(found.items())


# --------------------------------------------------------------------------- #
# Queries
# --------------------------------------------------------------------------- #
_PREFIXES = """
PREFIX obo: <http://purl.obolibrary.org/obo/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX oio: <http://www.geneontology.org/formats/oboInOwl#>
"""

# The meaningful marker relations (a single source of truth for both the sense
# classification and the query VALUES filter below). Restricting the redundant
# query to these drops generic super-property entailments — ``overlaps``,
# ``mereotopologically related to``, ``genomically related to`` — that are merely
# logical generalisations of the real marker relations, not distinct markers.
MARKER_RELATIONS = list(RELATION_SENSE)

_MARKER_VALUES = " ".join(f"<{r}>" for r in MARKER_RELATIONS)

# Inferred (redundant) CL → PR edges, with cell + relation labels.
RELATIONSHIPS_QUERY = (
    _PREFIXES
    + f"""
SELECT DISTINCT ?cell ?clab ?r ?rlab ?pr WHERE {{
  VALUES ?r {{ {_MARKER_VALUES} }}
  ?pr rdfs:isDefinedBy obo:pr.owl .
  ?cell rdfs:isDefinedBy obo:cl.owl .
  GRAPH <http://reasoner.renci.org/redundant> {{ ?cell ?r ?pr }}
  OPTIONAL {{ ?cell rdfs:label ?clab }}
  OPTIONAL {{ ?r rdfs:label ?rlab }}
}}
"""
)

# Directly asserted (nonredundant) CL → PR edges — the set used to flag whether
# a relationship is asserted vs inferred-only.
ASSERTED_QUERY = (
    _PREFIXES
    + """
SELECT DISTINCT ?cell ?r ?pr WHERE {
  ?pr rdfs:isDefinedBy obo:pr.owl .
  ?cell rdfs:isDefinedBy obo:cl.owl .
  GRAPH <http://reasoner.renci.org/nonredundant> { ?cell ?r ?pr }
}
"""
)

# Transitive sub-property relations *among the marker relations only* — used to
# prune property-hierarchy redundancy. The redundant graph materialises every
# super-property, so the same (cell, PR) appears under a specific relation and
# all its ancestors (e.g. ``has plasma membrane part`` ⊑ ``has part``); we keep
# only the most specific. (Redundancy entailed via property *chains* rather than
# the sub-property hierarchy is out of scope here.)
SUBPROPERTY_QUERY = (
    _PREFIXES
    + f"""
SELECT DISTINCT ?sub ?super WHERE {{
  VALUES ?sub {{ {_MARKER_VALUES} }}
  VALUES ?super {{ {_MARKER_VALUES} }}
  ?sub rdfs:subPropertyOf+ ?super .
  FILTER ( ?sub != ?super )
}}
"""
)

# Versions of the CL and PRO files Ubergraph has loaded. Ubergraph exposes
# ``owl:versionIRI`` (and, for CL, ``owl:versionInfo``) on the ontology header
# of each loaded file, in the file's own named graph. The ontology IRIs below
# are the headers Ubergraph holds for the import-free CL release and for PRO's
# asserted file. This query is separate from the marker queries above and does
# not change them.
VERSION_ONTOLOGIES = {
    "cl": "http://purl.obolibrary.org/obo/cl/cl-base.owl",
    "pro": "http://purl.obolibrary.org/obo/pr/pr-asserted.owl",
}
UNRECORDED = "unrecorded"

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

# Per-PR metadata: label, taxon (mouse/human only), all synonym scopes, dbxrefs.
# CD names can live in any synonym scope (or the label); UniProtKB xrefs on a
# taxon-tagged PR give the species-specific UniProt mapping.
PR_METADATA_QUERY = (
    _PREFIXES
    + """
SELECT DISTINCT ?pr
  (GROUP_CONCAT(DISTINCT STR(?plab); separator="|") AS ?label)
  (GROUP_CONCAT(DISTINCT STR(?species); separator="|") AS ?taxon)
  (GROUP_CONCAT(DISTINCT STR(?es); separator="|") AS ?exact_syn)
  (GROUP_CONCAT(DISTINCT STR(?rs); separator="|") AS ?rel_syn)
  (GROUP_CONCAT(DISTINCT STR(?bs); separator="|") AS ?broad_syn)
  (GROUP_CONCAT(DISTINCT STR(?ns); separator="|") AS ?narrow_syn)
  (GROUP_CONCAT(DISTINCT STR(?dbx); separator="|") AS ?xrefs)
WHERE {
  ?pr rdfs:isDefinedBy obo:pr.owl .
  ?cell rdfs:isDefinedBy obo:cl.owl .
  GRAPH <http://reasoner.renci.org/nonredundant> { ?cell ?r ?pr . }
  ?pr rdfs:label ?plab .
  OPTIONAL { ?pr oio:hasExactSynonym ?es }
  OPTIONAL { ?pr oio:hasRelatedSynonym ?rs }
  OPTIONAL { ?pr oio:hasBroadSynonym ?bs }
  OPTIONAL { ?pr oio:hasNarrowSynonym ?ns }
  OPTIONAL { ?pr oio:hasDbXref ?dbx }
  OPTIONAL {
    ?pr obo:RO_0002160|obo:RO_0002162 ?species .
    FILTER ( ?species IN (obo:NCBITaxon_10090, obo:NCBITaxon_9606) )
  }
} GROUP BY ?pr
"""
)


def uniprot_species_neutral_query(taxon_iri: str) -> str:
    """Mine UniProt IDs for species-neutral PR terms via their species subclass.

    A species-neutral PR used by CL has directly-asserted species-specific
    subclasses; the subclass scoped to ``taxon_iri`` carries the ``UniProtKB:``
    xref we want.
    """
    return (
        _PREFIXES
        + f"""
SELECT DISTINCT ?pr ?mxref WHERE {{
  GRAPH <http://reasoner.renci.org/ontology> {{
    ?pr rdfs:isDefinedBy obo:pr.owl .
    ?cell rdfs:isDefinedBy obo:cl.owl .
  }}
  GRAPH <http://reasoner.renci.org/nonredundant> {{
    ?cell ?r ?pr .
    ?mpr rdfs:subClassOf ?pr .
  }}
  GRAPH <http://reasoner.renci.org/redundant> {{
    ?mpr obo:RO_0002160|obo:RO_0002162 <{taxon_iri}> .
  }}
  GRAPH <http://reasoner.renci.org/ontology> {{
    ?mpr oio:hasDbXref ?mxref .
  }}
  FILTER ( STRSTARTS(STR(?mxref), "UniProtKB:") )
}}
"""
    )


# --------------------------------------------------------------------------- #
# Fetch + shape
# --------------------------------------------------------------------------- #
def fetch_relationships(query_fn: QueryFn = run_sparql) -> list[dict]:
    """Return CL → PR edges (inferred), flagged asserted vs inferred-only.

    A cell or relation can carry more than one ``rdfs:label`` (e.g. ``has part``
    vs ``has_part``); the raw query then repeats each edge once per label. We
    collapse to one label per entity and one edge per distinct (cell, relation,
    pr) triple.

    Edges are restricted to PR terms that are *directly asserted as a marker on
    some cell* (the nonredundant PR set). This keeps specific markers inherited
    by subtypes (flagged inferred-only) while dropping the generic PR-hierarchy
    generalisations the reasoner also entails — e.g. ``amino acid chain`` ("has
    part some amino acid chain"), which carry no cell-type-specific metadata.
    Terms in :data:`EXCLUDED_PRS` (e.g. the root ``protein`` class) are dropped
    too, even though they are asserted.

    Property-hierarchy redundancy is also removed: for each (cell, PR) pair we
    keep only the most specific relation(s), dropping any relation that is a
    super-property of another relation present for that pair (e.g. ``has part``
    when ``has plasma membrane part`` is also present). See
    :func:`fetch_relation_ancestors`.
    """
    asserted_rows = query_fn(ASSERTED_QUERY)
    asserted = {(r["cell"], r["r"], r["pr"]) for r in asserted_rows}
    asserted_prs = {r["pr"] for r in asserted_rows}
    ancestors = fetch_relation_ancestors(query_fn)

    cell_labels: dict[str, str] = {}
    relation_labels: dict[str, str] = {}
    edges: dict[tuple[str, str, str], dict] = {}
    relations_by_pair: dict[tuple[str, str], set[str]] = defaultdict(set)
    for row in query_fn(RELATIONSHIPS_QUERY):
        cell, relation, pr = row["cell"], row["r"], row["pr"]
        if pr not in asserted_prs or pr in EXCLUDED_PRS:
            continue
        if row.get("clab"):
            # Several labels (e.g. mid-rename): keep the same one every run.
            cell_labels[cell] = min(cell_labels.get(cell, row["clab"]), row["clab"])
        if row.get("rlab"):
            relation_labels[relation] = min(
                relation_labels.get(relation, row["rlab"]), row["rlab"]
            )
        relations_by_pair[(cell, pr)].add(relation)
        edges.setdefault(
            (cell, relation, pr),
            {
                "cell": cell,
                "relation": relation,
                "sense": sense_of(relation),
                "pr": pr,
                "asserted": (cell, relation, pr) in asserted,
            },
        )

    rels = []
    for (cell, relation, pr), edge in edges.items():
        present = relations_by_pair[(cell, pr)]
        # Drop this relation if it is a super-property of another relation also
        # present for the same (cell, PR): the specific one entails it.
        if any(relation in ancestors.get(other, ()) for other in present):
            continue
        edge["cell_label"] = cell_labels.get(cell, "")
        edge["relation_label"] = relation_labels.get(relation, curie(relation))
        rels.append(edge)
    return rels


def fetch_relation_ancestors(query_fn: QueryFn = run_sparql) -> dict[str, set[str]]:
    """Return each marker relation's super-properties *within the marker set*.

    Keyed by relation IRI; the value is the set of ancestor relation IRIs
    (transitive ``rdfs:subPropertyOf``). Used to prune redundant super-property
    edges in :func:`fetch_relationships`.
    """
    ancestors: dict[str, set[str]] = defaultdict(set)
    for row in query_fn(SUBPROPERTY_QUERY):
        ancestors[row["sub"]].add(row["super"])
    return ancestors


def fetch_versions(query_fn: QueryFn = run_sparql) -> dict[str, dict[str, str]]:
    """Return the CL and PRO versions Ubergraph reports, keyed ``cl`` / ``pro``.

    Each value is ``{"ontology_iri", "version_iri", "version_info"}``; a field
    Ubergraph does not expose is ``"unrecorded"``. A failing query is not
    fatal: the versions are provenance, not data, so both come back unrecorded.
    """
    out = {
        key: {
            "ontology_iri": iri,
            "version_iri": UNRECORDED,
            "version_info": UNRECORDED,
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


def _split(value: str) -> list[str]:
    """Split a ``|``-joined GROUP_CONCAT value into a clean list."""
    return [part for part in (value or "").split("|") if part]


def fetch_pr_metadata(query_fn: QueryFn = run_sparql) -> dict[str, dict]:
    """Return per-PR metadata keyed by PR IRI.

    ``cd`` holds the CD tokens detected across the label and all synonym scopes,
    as ``(token, source_scope)`` pairs (see :func:`find_cd_synonyms`).
    """
    meta: dict[str, dict] = {}
    for row in query_fn(PR_METADATA_QUERY):
        xrefs = _split(row.get("xrefs", ""))
        entry: dict[str, Any] = {
            "label": (row.get("label", "") or "").split("|")[0],
            "taxa": [TAXA[t] for t in _split(row.get("taxon", "")) if t in TAXA],
            "exact": _split(row.get("exact_syn", "")),
            "related": _split(row.get("rel_syn", "")),
            "broad": _split(row.get("broad_syn", "")),
            "narrow": _split(row.get("narrow_syn", "")),
            "xrefs": xrefs,
            # Species-specific UniProt: the PR is itself taxon-scoped.
            "uniprot": [x for x in xrefs if x.startswith("UniProtKB:")],
        }
        entry["cd"] = find_cd_synonyms(entry)
        meta[row["pr"]] = entry
    return meta


def fetch_uniprot_neutral(query_fn: QueryFn = run_sparql) -> dict[str, dict]:
    """Return species-neutral PR → UniProt IDs, keyed by PR IRI.

    Value is ``{"mouse": [...], "human": [...]}`` of UniProtKB CURIEs.
    """
    out: dict[str, dict] = {}
    for taxon_iri, species in TAXA.items():
        for row in query_fn(uniprot_species_neutral_query(taxon_iri)):
            entry = out.setdefault(row["pr"], {"mouse": [], "human": []})
            xref = row["mxref"]
            if xref not in entry[species]:
                entry[species].append(xref)
    return out


# --------------------------------------------------------------------------- #
# Rendering
# --------------------------------------------------------------------------- #
def _uniprot_for(pr: str, meta: dict, uniprot: dict) -> dict[str, list[str]]:
    """Collect UniProt IDs for a PR from both routes (species-specific + neutral)."""
    info = meta.get(pr, {})
    neutral = uniprot.get(pr, {})
    human = list(neutral.get("human", []))
    mouse = list(neutral.get("mouse", []))
    # Species-specific PR: attribute its own UniProt xref to its taxon(s).
    for up in info.get("uniprot", []):
        if "human" in info.get("taxa", []) and up not in human:
            human.append(up)
        if "mouse" in info.get("taxa", []) and up not in mouse:
            mouse.append(up)
    # Query results arrive in varying order; sort for stable output.
    return {"human": sorted(human), "mouse": sorted(mouse)}


def _marker_line(rel: dict, meta: dict, uniprot: dict) -> str:
    """One markdown bullet describing a single PR marker."""
    pr = rel["pr"]
    info = meta.get(pr, {})
    label = info.get("label") or curie(pr)
    parts = [f"`{curie(pr)}` {label}"]
    cd = info.get("cd", [])
    if cd:
        parts.append("CD: " + ", ".join(f"{tok} ({scope})" for tok, scope in cd))
    ups = _uniprot_for(pr, meta, uniprot)
    if ups["human"]:
        parts.append(f"UniProt(human): {', '.join(ups['human'])}")
    if ups["mouse"]:
        parts.append(f"UniProt(mouse): {', '.join(ups['mouse'])}")
    if not rel["asserted"]:
        parts.append("_(inferred only)_")
    return "- " + " — ".join(parts)


def version_summary(versions: dict[str, dict[str, str]] | None, key: str) -> str:
    """One-line version string for headers (``unrecorded`` when unknown)."""
    entry = (versions or {}).get(key, {})
    return entry.get("version_iri") or UNRECORDED


def render_markdown(
    rels: list[dict],
    meta: dict,
    uniprot: dict,
    versions: dict[str, dict[str, str]] | None = None,
    query_date: str | None = None,
    endpoint: str = ENDPOINT,
) -> str:
    """Render the CL-centric markdown report."""
    cells = sorted(
        {(r["cell"], r["cell_label"]) for r in rels},
        key=lambda c: c[0],
    )
    n_asserted = sum(1 for r in rels if r["asserted"])

    lines = [
        "# CL → PR (Cell Ontology → PRO) marker relationships",
        "",
        f"_Generated {query_date or repro.generated_date()} from {endpoint}._",
        "",
        f"- CL version (Ubergraph): `{version_summary(versions, 'cl')}`",
        f"- PRO version (Ubergraph): `{version_summary(versions, 'pro')}`",
        "",
        "Auto-generated by `soulcap-cl-pro` — **do not hand-edit**; "
        "regenerate with `uv run soulcap-cl-pro`.",
        "",
        f"- Cell types: **{len(cells)}**",
        f"- CL→PR edges (inferred): **{len(rels)}** "
        f"(of which directly asserted: **{n_asserted}**)",
        "",
        "Relation senses: positive = *has plasma membrane part* / *expresses* / "
        "*has part*; negative = *lacks (plasma membrane) part*; high/low = "
        "*has high/low plasma membrane amount*. Markers flagged "
        "_(inferred only)_ are not directly asserted on the cell type.",
        "",
    ]

    for cell, cell_label in cells:
        heading = f"## {curie(cell)}"
        if cell_label:
            heading += f" — {cell_label}"
        lines.append(heading)
        lines.append("")
        cell_rels = [r for r in rels if r["cell"] == cell]
        for sense in SENSE_ORDER:
            bucket = sorted(
                (r for r in cell_rels if r["sense"] == sense),
                key=lambda r: meta.get(r["pr"], {}).get("label") or r["pr"],
            )
            if not bucket:
                continue
            lines.append(f"**{SENSE_HEADING[sense]}**")
            lines.append("")
            lines.extend(_marker_line(r, meta, uniprot) for r in bucket)
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


TSV_COLUMNS = [
    "cell",
    "cell_label",
    "relation",
    "relation_label",
    "sense",
    "asserted",
    "pr",
    "pr_label",
    "cd_synonym",
    "uniprot_human",
    "uniprot_mouse",
    "xrefs",
]


def render_tsv(rels: list[dict], meta: dict, uniprot: dict) -> str:
    """Render one TSV row per (cell, relation, pr)."""
    out = ["\t".join(TSV_COLUMNS)]
    ordered = sorted(rels, key=lambda r: (r["cell"], r["sense"], r["pr"]))
    for r in ordered:
        info = meta.get(r["pr"], {})
        ups = _uniprot_for(r["pr"], meta, uniprot)
        row = [
            curie(r["cell"]),
            r["cell_label"],
            curie(r["relation"]),
            r["relation_label"],
            r["sense"],
            str(r["asserted"]),
            curie(r["pr"]),
            info.get("label", ""),
            "; ".join(f"{tok} ({scope})" for tok, scope in info.get("cd", [])),
            "; ".join(ups["human"]),
            "; ".join(ups["mouse"]),
            # GROUP_CONCAT order varies between runs; sort for a stable file.
            "; ".join(sorted(info.get("xrefs", []))),
        ]
        out.append("\t".join(_clean_tsv(v) for v in row))
    return "\n".join(out) + "\n"


def _clean_tsv(value: str) -> str:
    """Strip tab/newline characters that would break TSV columns."""
    return (value or "").replace("\t", " ").replace("\n", " ").replace("\r", " ")


# --------------------------------------------------------------------------- #
# Orchestration + CLI
# --------------------------------------------------------------------------- #
QUERIES = {
    "relationships": RELATIONSHIPS_QUERY,
    "asserted": ASSERTED_QUERY,
    "subproperty": SUBPROPERTY_QUERY,
    "pr_metadata": PR_METADATA_QUERY,
    "uniprot_species_neutral_mouse": uniprot_species_neutral_query(
        "http://purl.obolibrary.org/obo/NCBITaxon_10090"
    ),
    "uniprot_species_neutral_human": uniprot_species_neutral_query(
        "http://purl.obolibrary.org/obo/NCBITaxon_9606"
    ),
    "versions": VERSION_QUERY,
}

PROVENANCE_NAME = "cl_pro_relationships.provenance.json"


def build_provenance(
    tsv_path: Path,
    versions: dict[str, dict[str, str]],
    endpoint: str = ENDPOINT,
    query_date: str | None = None,
    note: str = "",
) -> dict:
    """Provenance record for a marker table (see :data:`PROVENANCE_NAME`)."""
    record: dict[str, Any] = {
        "endpoint": endpoint,
        "query_date": query_date or repro.generated_date(),
        "cl_version": versions["cl"],
        "pro_version": versions["pro"],
        "query_sha256": {
            name: repro.sha256_text(text) for name, text in sorted(QUERIES.items())
        },
        "tsv": tsv_path.name,
        "tsv_sha256": repro.sha256_file(tsv_path),
    }
    if note:
        record["note"] = note
    return record


def write_provenance(path: Path, record: dict) -> None:
    path.write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def record_versions_only(
    reports_dir: Path = DEFAULT_REPORTS_DIR,
    query_fn: QueryFn = run_sparql,
    endpoint: str = ENDPOINT,
) -> Path:
    """Write the sidecar for an existing TSV without regenerating the table.

    Used once to add provenance to a table made before sidecars existed. The
    versions are those Ubergraph has loaded *now*, so the sidecar says so.
    """
    tsv_path = reports_dir / "cl_pro_relationships.tsv"
    versions = fetch_versions(query_fn)
    record = build_provenance(
        tsv_path,
        versions,
        endpoint,
        note=(
            "Versions were read from Ubergraph when this sidecar was written, "
            "not when the TSV was generated; the TSV predates the sidecar."
        ),
    )
    out = reports_dir / PROVENANCE_NAME
    write_provenance(out, record)
    return out


def load_provenance(reports_dir: Path = DEFAULT_REPORTS_DIR) -> dict | None:
    """Read the sidecar if present, else ``None``."""
    path = reports_dir / PROVENANCE_NAME
    if not path.exists():
        return None
    data: dict = json.loads(path.read_text(encoding="utf-8"))
    return data


def generate(
    reports_dir: Path = DEFAULT_REPORTS_DIR,
    query_fn: QueryFn = run_sparql,
    endpoint: str = ENDPOINT,
) -> tuple[Path, Path]:
    """Fetch from Ubergraph and write the markdown + TSV reports and sidecar."""
    reports_dir.mkdir(parents=True, exist_ok=True)
    print("Fetching CL -> PR relationships ...")
    rels = fetch_relationships(query_fn)
    print("Fetching PR metadata ...")
    meta = fetch_pr_metadata(query_fn)
    print("Mining species-neutral UniProt mappings ...")
    uniprot = fetch_uniprot_neutral(query_fn)
    print("Reading CL and PRO versions ...")
    versions = fetch_versions(query_fn)
    query_date = repro.generated_date()

    md_path = reports_dir / "cl_pro_relationships.md"
    tsv_path = reports_dir / "cl_pro_relationships.tsv"
    md_path.write_text(
        render_markdown(rels, meta, uniprot, versions, query_date, endpoint),
        encoding="utf-8",
        newline="\n",
    )
    tsv_path.write_text(render_tsv(rels, meta, uniprot), encoding="utf-8", newline="\n")
    write_provenance(
        reports_dir / PROVENANCE_NAME,
        build_provenance(tsv_path, versions, endpoint, query_date),
    )

    n_cells = len({r["cell"] for r in rels})
    print(
        f"Wrote {md_path.name} and {tsv_path.name} "
        f"({n_cells} cell types, {len(rels)} edges; "
        f"CL {version_summary(versions, 'cl')}, "
        f"PRO {version_summary(versions, 'pro')})."
    )
    return md_path, tsv_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--endpoint",
        default=ENDPOINT,
        help="SPARQL endpoint URL (default: Ubergraph).",
    )
    parser.add_argument(
        "--reports-dir",
        type=Path,
        default=DEFAULT_REPORTS_DIR,
        help="Output directory for the reports.",
    )
    parser.add_argument(
        "--record-versions-only",
        action="store_true",
        help="Do not regenerate the table: only write "
        f"{PROVENANCE_NAME} for the existing TSV (versions as of now).",
    )
    args = parser.parse_args(argv)

    def query_fn(query: str) -> list[dict[str, str]]:
        return run_sparql(query, endpoint=args.endpoint)

    try:
        if args.record_versions_only:
            out = record_versions_only(args.reports_dir, query_fn, args.endpoint)
            print(f"Wrote {out}")
            return 0
        generate(args.reports_dir, query_fn=query_fn, endpoint=args.endpoint)
    except Exception as exc:  # noqa: BLE001 - surface a clean CLI error
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
