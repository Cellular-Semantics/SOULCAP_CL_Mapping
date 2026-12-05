# Curated mapping registry

The Google Sheet owns SOULCAP source definitions. These tracked tables own
this repository's identifiers and proposed mapping decisions.

- `soulcap_entities.tsv`: 127 permanent, locally assigned `SOULCAP:SCnnnnnn`
  identifiers. They are not official SOULCAP identifiers. Never renumber or
  reuse them. Initial numbering follows the migration snapshot's ordering;
  subsequent resolution does not use row numbers.
- `curated_mappings.tsv`: the 80 migrated proposals, including existing notes,
  uncertainty, and the four recorded monocyte-family sheet confirmations.
  `legacy_subject_id` preserves the old abbreviation-based export ID.

Resolution uses abbreviation, parent, and WB/PBMC context. If that combination
is duplicated, a SHA-256 signature of the four marker columns selects the
correct row. Changes to an ambiguous profile remain `unregistered:` until a
curator updates the registry. For a renamed entity, update its lookup columns
while retaining its subject ID; add a new entity with a new ID only when it
really is a new definition. An explicit `subject_id` on an input row permits
stable resolution after renaming. Changing labels never changes an existing ID.

Edit proposed decisions in `curated_mappings.tsv`, then run `uv run soulcap-sssom`.
This generates SSSOM, a Markdown review, and a sidecar of input SHA-256 hashes.
Use `--source`, `--mappings`, `--tsv`, `--out`, and `--review-out` for explicit
inputs or alternate output locations. Source profiles are read, not edited.

`match_type` is directional from SOULCAP to CL: Exact means proposed
equivalence, Broad means CL is broader, Narrow means CL is narrower, and
Related records a relationship without asserting equivalence or containment.
Migration preserves all existing match types; it does not certify them.

`review_status` starts at `needs_review`: previous proposals were not treated
as a fresh sign-off. Record actual curator review explicitly. Lexical,
literature, and curator evidence have separate fields; blank means not
recorded in structured form. Original narrative evidence is retained in
`reports/candidate_cl_mappings_narrative.md`. Do not invent citations when
transferring evidence from that archive.

`literature_evidence` holds evidence IDs from
[literature/evidence.tsv](../literature/evidence.tsv), `|`-separated (for
example `EV00315|EV00316`). Each cited row must be a verified quote
(`verified = yes`); `soulcap-audit` reports a missing or unverified ID as
`literature_evidence_unverified`, and warns (`literature_only_qualifies`)
when every cited quote qualifies rather than supports the proposal. All 80
proposals cite literature since 4 Dec 2026; see
[reports/mapping_audit_2026-12.md](../reports/mapping_audit_2026-12.md#literature-support).

`evidence_override` is historical provenance only and no longer controls
computed marker evidence or confidence. The actual sheet CL ID is compared
with each proposal on every export; agreement does not erase phenotype
conflicts. Numeric confidence is omitted until it can be calibrated against
reviewed examples.

The evidence engine reports required-marker matches, contradictions, unknown
clauses, ideal-marker conflicts, direct versus inferred support, and extra CL
markers that the SOULCAP panel does not test. Missing axioms are unknown,
including under negation. Even complete marker support does not establish
equivalence, taxon compatibility, tissue context, or literature validity.
The current axiom index uses the CL-PRO snapshot's CD synonym tokens; markers
without such tokens remain unknown. Protein/complex resolution and species
constraints are separate future matching improvements.

The SSSOM `comment` contains structured JSON evidence and retained provenance.
All exports remain proposals. The generated Markdown is a readable view of
the same rows, not a second decision source.

## Provenance columns

The last six columns of `curated_mappings.tsv` record who made each mapping,
when, with what. `soulcap-sssom` exports them as SSSOM mapping slots.

| Column | SSSOM slot | Content |
|---|---|---|
| `mapping_date` | `mapping_date` | Date the mapping was asserted, `YYYY-MM-DD`. |
| `author_id` | `author_id` | ORCID(s) or other identifying URIs/CURIEs of whoever proposed it, `\|`-separated. |
| `reviewer_id` | `reviewer_id` | Same, for whoever reviewed and confirmed it. Only a human fills this. |
| `mapping_tool` | `mapping_tool` | Tool or skill that produced the proposal, e.g. `soulcap-cl-matching`. |
| `mapping_tool_version` | `mapping_tool_version` | Version of that tool; for a skill, the repo commit. |
| `ai_model` | `other`, as `ai_model=<model id>` | Model ID when an AI agent proposed the row. SSSOM has no AI-model slot; `other` holds pipe-separated key-value pairs for properties outside the spec. |

Blank means "not recorded", never "none". Only recorded values are exported.
The loader (`registry.load_mappings`) rejects a `mapping_date` that is not
`YYYY-MM-DD`. Before this change `soulcap-sssom` stamped every row with
`mapping_tool: soulcap-sssom`, which names the exporter, not the tool that made
the decision; the export now carries only what the row records.

### `mapping_date` backfill (4 December 2026)

All 80 rows were backfilled from git history, with nothing guessed:

1. Before the registry existed (until commit `f1e0772`, 11 September 2026) the
   decisions lived in the Python list `CURATED_MAPPINGS` in
   `src/soulcap_cl_mapping/sssom_export.py`.
2. For each row, the history of that file was walked commit by commit; the
   module was executed at each commit and the list read, and the row's
   `(abbreviation, cl_id)` pair was looked up. `mapping_date` is the author date
   (`git log --format=%as`) of the earliest commit in which the pair appears.
3. A row not found there would have been looked up by `(subject_id, cl_id)` in
   the history of `mappings/curated_mappings.tsv` itself. None were needed.

All 80 proposals first appear on 2026-07-24. `author_id`, `reviewer_id`,
`mapping_tool`, `mapping_tool_version` and `ai_model` stay blank: git history
does not state them unambiguously (commit authors are accounts, not ORCIDs,
and commits do not record which model proposed a mapping). The date is when a
proposal first entered the repo, not a review date.

Adding these columns changed the bytes of `curated_mappings.tsv` but not the
set of subject IDs, so the benchmark reserve partition is unchanged; only the
file's SHA-256 recorded in `benchmark_reserve.json` was updated (4 December 2026).
