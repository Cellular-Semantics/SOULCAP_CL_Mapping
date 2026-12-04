# src/

All Python code, in the package `soulcap_cl_mapping`. Command-line entry points
are declared in [pyproject.toml](../pyproject.toml) and run with
`uv run <command>`. Tests live in `tests/` (one `test_<module>.py` per module)
and must keep coverage at or above 80%.

## Modules by pipeline stage

| Stage | Module | Command |
|---|---|---|
| Source data | `sync_sheets.py` | `soulcap-sync` |
| Marker grammar | `marker_syntax.py` (parser, validator, token extraction) | `soulcap-validate`, `soulcap-tokens` |
| | `phenotype.py` (evaluates parsed marker expressions against evidence) | library |
| Token → protein | `marker_map.py` | `soulcap-map` |
| | `hgnc_map.py` | `soulcap-hgnc` |
| | `marker_resolution.py` (per-token allow/withhold policies) | library |
| CL reference data | `cl_pro.py` (CL→PRO axioms from Ubergraph, plus a sidecar recording the CL and PRO versions Ubergraph had loaded) | `soulcap-cl-pro` |
| CL reference data | `cl_go.py` (CL→GO-complex marker axioms from Ubergraph with a version sidecar; loads and checks the token → GO map in `marker_mappings/marker_go_complexes.tsv`; GO axioms are used by default by the matcher, the evaluation, the audit, the SSSOM export and the fully-resolved report) | `soulcap-cl-go` |
| | `candidate_index.py` (alias/protein resolution, lexical cache) | `soulcap-cache-terms` |
| Matching | `cl_match.py` | `soulcap-match` |
| | `oak_match.py` (also prints which CL release the cached OAK database holds), `ols4_lookup.py` | `soulcap-oak-match`, `soulcap-lookup` |
| Mapping decisions | `registry.py` (entity IDs, curated decisions) | library |
| | `mapping_evidence.py` (marker evidence per mapping) | library |
| | `mapping_export.py`, `sssom_export.py` (entry point) | `soulcap-sssom` |
| Audit and evaluation | `audit.py` + `audit_dashboard.html` (template) | `soulcap-audit` |
| | `evaluation.py` | `soulcap-evaluate` |
| | `resolution_audit.py` | `soulcap-resolution-audit` |
| | `resolved_types.py` (cell types whose markers all resolve to PRO) | `soulcap-resolved` |
| | `regression_triage.py` | `uv run python -m soulcap_cl_mapping.regression_triage` |
| Literature | `europepmc_search.py`, `pubmed_search.py` | `soulcap-europepmc`, `soulcap-pubmed` |
| | `snippet_cache.py`, `report_validator.py` (citation-traversal support) | `soulcap-cache`, `soulcap-validate-report` |
| | `pro_species_support.py` (used by the `pro-marker-species-support` skill and `soulcap-audit`: scoping, plus the human/mouse status vocabulary and `not_applicable` rules) | library |
| | `literature_evidence.py` (evidence table: migrate, verify against Europe PMC, views) | `soulcap-evidence` |
| Reproducibility | `repro.py` (deterministic timestamps, POSIX paths, SHA-256 helpers used by generators) | library |
| | `rebuild.py` (runs the pipeline in order; `--check` regenerates in a temporary copy and compares with the committed outputs; network steps only with `--online`) | `soulcap-rebuild` |
| | `snippet_archive.py` (packs the gitignored `reports/citation_traversal/` cache into a dated `.tar.gz` with a SHA-256 manifest, for a GitHub release made by hand) | `soulcap-archive-snippets` |
| Checks | `id_check.py` (every ontology, UniProt and HGNC ID in curated tables and hand-written Markdown checked against OLS4, UniProt and HGNC: missing, obsolete or mislabelled IDs fail; reviewed exceptions in `reports/id_check_reviewed.tsv`) | `soulcap-check-ids` |
| | `cl_error_check.py` (candidate errors in CL terms from `cl-edit.owl`: malformed, nonexistent or one-digit-off PMIDs, typos, definitions that disagree with the hierarchy, and marker conflicts between labels, definitions and marker axioms (names from `reports/cl_pro_relationships.tsv`); flags the immune cell hierarchy; skips `reports/cl_error_check_ledger.tsv`) | `soulcap-cl-error-check` |
| | `sheet_proposal.py` (proposed copy of the `Marker Combinations` sheet for SOULCAP sign-off: adds SOULCAP IDs, rewrites marker strings with general rules plus `reports/proposed_sheet_overrides.tsv`, fills CL IDs that match by name, lists changes and questions for Kelly) | `soulcap-propose-sheet` |
| | `quote_check.py` (freezes verified quotes in `literature/evidence.tsv` with fingerprints in `evidence_quote_lock.tsv`; checks PMID-cited doc quotes against verified rows) | `soulcap-check-quotes` |

See [docs/pipeline.md](../docs/pipeline.md) for how the stages connect.
