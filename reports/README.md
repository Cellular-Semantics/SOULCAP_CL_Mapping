# reports/

Current outputs only. Every tracked file in this folder is listed below.
Old experiment runs live in [archive/](../archive/2026-09_resolver_experiments/README.md),
literature evidence in [literature/](../literature/), and planning documents in
[docs/planning/](../docs/planning/).

**Generated** files are rewritten by the command shown; never hand-edit them.
**Curated** files are maintained by hand (or by a skill) and cannot be regenerated.

## Mapping proposals

| File | What it is | Produced by | Type |
|---|---|---|---|
| [candidate_cl_mappings.sssom.tsv](candidate_cl_mappings.sssom.tsv) | Proposed SOULCAP→CL mappings in standard SSSOM format, with per-mapping marker evidence as JSON in `comment` | `uv run soulcap-sssom` (from [mappings/curated_mappings.tsv](../mappings/curated_mappings.tsv)) | Generated |
| [candidate_cl_mappings.md](candidate_cl_mappings.md) | Readable view of the same rows (Milestone 4 deliverable) | `uv run soulcap-sssom` | Generated |
| [candidate_cl_mappings.sssom.provenance.json](candidate_cl_mappings.sssom.provenance.json) | SHA-256 hashes of the inputs used for the export | `uv run soulcap-sssom` | Generated |
| [candidate_cl_mappings_narrative.md](candidate_cl_mappings_narrative.md) | Pre-migration rationale and sheet-confirmation notes, kept for provenance | Hand-written (frozen archive of old rationale) | Curated |
| [candidate_cl_mappings_batch.tsv](candidate_cl_mappings_batch.tsv) | Marker-axiom-only candidate shortlist for every SOULCAP row. Unreviewed draft | `uv run soulcap-match --batch` | Generated |
| [candidate_cl_mappings_agreement.tsv](candidate_cl_mappings_agreement.tsv) | Marker vs lexical agreement shortlist. **Stale**: predates the parser/identity migration; regenerate before use | `uv run soulcap-match --batch --lexical` | Generated |

## Audit and evaluation

| File | What it is | Produced by | Type |
|---|---|---|---|
| [audit_dashboard.html](audit_dashboard.html) | Offline, filterable dashboard of entities, proposals, findings, marker coverage, gaps, provenance and species evidence (human and mouse status per CL marker: `supported`, `contradicted`, `no_evidence_found`, `not_applicable`, `not_assessed`; only `contradicted` raises a finding) | `uv run soulcap-audit` | Generated |
| [audit_summary.md](audit_summary.md) | Text summary of the same audit | `uv run soulcap-audit` | Generated |
| [audit_data.json](audit_data.json) | Data behind the dashboard | `uv run soulcap-audit` | Generated |
| [matcher_evaluation.md](matcher_evaluation.md), [matcher_evaluation.tsv](matcher_evaluation.tsv), [matcher_evaluation.json](matcher_evaluation.json) | How well the matcher retrieves the proposed CL targets (provisional agreement, not accuracy) | `uv run soulcap-evaluate` | Generated |
| [fully_resolved_summary.md](fully_resolved_summary.md), [fully_resolved_cell_types.tsv](fully_resolved_cell_types.tsv), [fully_resolved_cl_terms.tsv](fully_resolved_cl_terms.tsv) | Cell types whose markers all resolve to a single PRO term (strict and lenient rules), the CL terms they reach, and which tokens block the rest. See [docs/marker_resolution.md](../docs/marker_resolution.md#fully-resolved-cell-types-soulcap-resolved) | `uv run soulcap-resolved` | Generated |
| [marker_resolution_audit.md](marker_resolution_audit.md), [marker_resolution_audit.tsv](marker_resolution_audit.tsv), [marker_resolution_audit.json](marker_resolution_audit.json) | Effect of the per-token resolution policies in [marker_mappings/marker_resolution.tsv](../marker_mappings/marker_resolution.tsv) on axiom links and mapping evidence | `uv run soulcap-resolution-audit` | Generated |

`uv run python -m soulcap_cl_mapping.regression_triage` writes to
`reports/regression-triage/` by default. No current run is committed; the
September 2026 run is [archived](../archive/2026-09_resolver_experiments/regression-triage/README.md).

## Source data checks and SOULCAP feedback

| File | What it is | Produced by | Type |
|---|---|---|---|
| [marker_validation.md](marker_validation.md) | Marker strings that fail the EBNF grammar | `uv run soulcap-sync` or `uv run soulcap-validate` | Generated |
| [marker_string_issues.md](marker_string_issues.md) | Reviewed list of marker-string errors and inconsistencies in the sheet | Hand-written | Curated |
| [proposed_marker_fixes.xlsx](proposed_marker_fixes.xlsx) | Proposed corrections to send to SOULCAP (August 2026; superseded by `marker_combinations_proposed.xlsx`) | Hand-written | Curated |
| [marker_combinations_proposed.xlsx](marker_combinations_proposed.xlsx) | Proposed copy of the `Marker Combinations` sheet for Kelly to sign off (agreed 9 Nov 2026): our SOULCAP IDs added, marker strings rewritten to the standard form, CL IDs filled where the name matches, changed cells highlighted. Tabs: Read me, the proposed sheet, Changes (one row per changed cell, with an Agree column), For Kelly (open questions), CL mappings (every proposal and its review status) | `uv run soulcap-propose-sheet` (after `soulcap-sync`) | Generated |
| [proposed_sheet_overrides.tsv](proposed_sheet_overrides.tsv) | Judgement-call fixes the general rewrite rules can't make (e.g. where an unclosed bracket should close), each flagged for Kelly. Applied only while the sheet cell still holds `current_value` | Hand-written; read by `soulcap-propose-sheet` | Curated |
| [id_check_reviewed.tsv](id_check_reviewed.tsv) | `soulcap-check-ids` findings a person has reviewed and accepted for now (e.g. a CL rename awaiting a mapping decision). A row covers only the exact written and current labels it names, so a later change at the source fails again. Columns: `path`, `id`, `kind`, `written_label`, `current_label`, `decision`, `reviewed_by`, `reviewed_on` | Hand-maintained after review; never added by an agent on its own | Curated |
| [soulcap_feedback.tsv](soulcap_feedback.tsv) | **Draft, not sent.** Rows for SOULCAP to fix: (0) general rules, e.g. no spaces inside marker names; (a) marker strings with syntax errors or that split wrongly, with a suggested fix where one is obvious and passes the grammar; (b) rows with an empty *Required phenotypic markers* column. Built 2026-09-28 from the 2026-09-18 sync and `proposed_marker_fixes.xlsx` | One-off script, then hand-reviewed | Curated |

## Cell Ontology reference snapshots

These are generated, but they are inputs to other code and need network access
(or a specific local database) to rebuild, so they stay committed.

| File | What it is | Produced by | Type |
|---|---|---|---|
| [cl_pro_relationships.tsv](cl_pro_relationships.tsv) | One row per (CL cell type, relation, PRO marker) axiom | `uv run soulcap-cl-pro` (Ubergraph SPARQL) | Generated snapshot |
| [cl_go_relationships.tsv](cl_go_relationships.tsv) | One row per (CL cell type, marker relation, GO term) axiom, e.g. `has plasma membrane part` the alpha-beta TCR complex or an immunoglobulin complex. Kept separate from the PRO table. Used by default (since 4 Dec 2026) wherever marker evidence is computed, through `marker_mappings/marker_go_complexes.tsv`; `soulcap-match` and `soulcap-evaluate` take `--no-go-complexes` | `uv run soulcap-cl-go` (Ubergraph SPARQL) | Generated snapshot |
| [cl_go_relationships.provenance.json](cl_go_relationships.provenance.json) | Provenance of the GO table: endpoint, query date, CL and GO versions Ubergraph had loaded, SHA-256 of each query and of the TSV | `uv run soulcap-cl-go` | Generated snapshot |
| [cl_pro_relationships.provenance.json](cl_pro_relationships.provenance.json) | Provenance of the table above: endpoint, query date, the CL and PRO versions Ubergraph had loaded (`owl:versionIRI`), SHA-256 of every query text and of the TSV. `soulcap-sssom` copies the versions into its own provenance file. Added 2026-12-04 for a table made earlier, so its versions were read then, not when the TSV was generated (the file says so) | `uv run soulcap-cl-pro` (`--record-versions-only` writes just this file) | Generated snapshot |
| [cl_pro_relationships.md](cl_pro_relationships.md) | Readable view: each CL cell type with its PRO markers grouped by sense | `uv run soulcap-cl-pro` | Generated snapshot |
| [cl_lexical_cache.json](cl_lexical_cache.json) | Active CL labels and exact synonyms for offline lexical matching | `uv run soulcap-cache-terms` (local OAK database) | Generated snapshot |

## Gaps and upstream issues

| File | What it is | Produced by | Type |
|---|---|---|---|
| [gaps.tsv](gaps.tsv) | Cases with no good CL match, CL/marker conflicts, CL axiom gaps, or sheet data problems. Filed as GitHub issues by the `gap-issue-filing` skill | Hand-maintained | Curated |
| [cl_term_issues.md](cl_term_issues.md) | Proposed Cell Ontology corrections found during mapping | Hand-maintained | Curated |
| [pro_marker_species_support.tsv](pro_marker_species_support.tsv) | Is each CL marker assertion valid in human, mouse, or both? One row per directly asserted PRO marker on (a) every mapped CL term (87 pairs) and (b) every term under group 1 ILC, natural killer cell included (NK audit, `audit_batch = nk_2026-10`). The first 10 columns are the original human-only check (issue #11, read-only). `human_status` / `mouse_status` hold one value each: `supported`, `contradicted` (evidence against; any supporting quote goes in `counter_citation`/`counter_quote`), `no_evidence_found` (searched, nothing found; *not* a contradiction), `not_applicable` (term or PRO protein limited to the other species, or a human-only marker such as HLA-DRA or NCAM1/CD56 for mouse), or blank (not assessed). `species_scope` summarises them as `human`/`mouse`/`both`/`unresolved`. `human_*`/`mouse_*` hold the citation and exact quote, `note` and `checked_on` the reasoning and date. Where they disagree with the legacy `species_support`, the new columns take precedence | `pro-marker-species-support` skill; every quote checked against the paper's full text or abstract | Curated |
| [mapping_audit_2026-12.md](mapping_audit_2026-12.md) | Audit of all 80 proposed mappings against current CL PRO and GO marker axioms (4 Dec 2026, `mapping-audit` skill): what changed since the proposals were made, flagged proposals for Dr. Diehl and David, and a table of all 80 with their cited literature (138 verified quotes added the same day). Evidence half of Milestone 3 | `mapping-audit` skill | Curated |
| [nk_marker_audit_2026-10.md](nk_marker_audit_2026-10.md) | NK and group 1 ILC marker audit for Dr. Diehl (meeting 2026-10-05): counts per status, the HLA-DRA and CD56 cases, other CL issue candidates, open questions | Hand-written from `pro_marker_species_support.tsv` | Curated |
| [nk_hladr_conflicts_2026-10.tsv](nk_hladr_conflicts_2026-10.tsv) | One sheet of the conflicting "lacks HLA-DRA" NK assertions (`CL:0000938`, `CL:0000939`): definition PMIDs, what they say, quotes for and against. To attach to the CL issue | Hand-maintained | Curated |
| [nk_t_cell_wording_2026-10.tsv](nk_t_cell_wording_2026-10.tsv) | The 11 NK terms (all mouse, under `CL:0000623`) whose definitions say "NK1.1-positive T cell" instead of natural killer cell (draft B6c, approved by Dr. Diehl on 14 Oct 2026): current and proposed definition, asserted parents, definition references. Pulled from Ubergraph and OLS4 on 14 Oct 2026 | Query, then hand-checked | Curated |
| [cl_error_check_ledger.tsv](cl_error_check_ledger.tsv) | Every CL error candidate already decided by the `cl-error-check` skill: `reported` (written up in `docs/cl_errors_simple.md` or `docs/cl_errors_for_decision.md`, or archived in `archive/cl_errors_fixed.md` once fixed) or `rejected` (checked, not an error), with the date and a reason. `soulcap-cl-error-check` skips these | `cl-error-check` skill | Curated |
| [nkt_hierarchy_2026-10.tsv](nkt_hierarchy_2026-10.tsv) | Every term under `CL:0000814` mature NK T cell (16 terms, CL release 2026-06-08): parents, synonyms, definition and references, logical definition, taxon, marker axioms and a review note per term. Pulled from OLS4 on 14 Oct 2026 for the mature NKT review ([../docs/nkt_hierarchy_review_2026-10.md](../docs/nkt_hierarchy_review_2026-10.md)) | Query, then hand-checked | Curated |
| [plasmablast_marker_audit_2026-10.md](plasmablast_marker_audit_2026-10.md) | Plasmablast markers and lineage, with a proposal to move them from the species-agnostic term to a species-specific child (meeting 2026-10-05) | Hand-written | Curated |

## Not tracked

`reports/citation_traversal/` holds snippet caches and summaries from the
`citation-traversal` skill. It is gitignored and regenerable.

## Adding a file here

Put a new output here only if it is a current result that people should read.
Add a row to this README in the same commit. One-off experiments go in
`archive/<date>_<topic>/` with their own README.
