# GO-complex marker matching trial (4 December 2026)

**Outcome: adopted.** Alex approved the seven mappings on 4 Dec 2026 (item F9
was addressed to Dr. Diehl, who had no time for it, so Alex made the call). GO
matching is now on by default in `soulcap-match`, `soulcap-evaluate`,
`soulcap-audit`, `soulcap-sssom` and `soulcap-resolved`, the map's rows have
status `approved`, and the committed `reports/matcher_evaluation.*` shows the
"With GO" column below. `--no-go-complexes` turns it off in the matcher and
the evaluation. The text below is the trial as it was run.

For David's sign-off on item F9 in
[docs/feedback_from_dr_osumi_sutherland.md](../../docs/feedback_from_dr_osumi_sutherland.md):
should the TCR and immunoglobulin tokens be matched to the GO complexes that
CL uses for them? Nothing here changes the default matcher; the tokens stay
`withhold` in [marker_resolution.tsv](../../marker_mappings/marker_resolution.tsv).

## The problem

CL encodes some flow cytometry markers as GO protein complexes, not PRO
proteins, with the same marker relations (has plasma membrane part,
lacks_plasma_membrane_part, has high/low plasma membrane amount). For example
`CL:0000789 alpha-beta T cell` has plasma membrane part
`GO:0042105 alpha-beta T cell receptor complex`, and
`CL:0000788 naive B cell` has plasma membrane part
`GO:0071738 IgD immunoglobulin complex`. The marker table the matcher reads
(`reports/cl_pro_relationships.tsv`) only keeps PRO targets, so the matcher
never saw these axioms, and SOULCAP's TCRab, TCRgd, IgD, IgM, IgG, IgA and IgE
markers could never match anything.

## What was built

- `soulcap-cl-go` ([cl_go.py](../../src/soulcap_cl_mapping/cl_go.py)) queries
  Ubergraph for CL's GO marker axioms and writes
  [reports/cl_go_relationships.tsv](../../reports/cl_go_relationships.tsv)
  (3,516 axioms on 914 CL terms, 57 GO terms; CL release 2026-06-08, GO
  release 2026-07-26, recorded in its provenance sidecar). The PRO table is
  untouched.
- [marker_mappings/marker_go_complexes.tsv](../../marker_mappings/marker_go_complexes.tsv),
  the trial map: TCRab → `GO:0042105 alpha-beta T cell receptor complex`,
  TCRgd → `GO:0042106 gamma-delta T cell receptor complex`, IgD →
  `GO:0071738 IgD immunoglobulin complex`, IgM →
  `GO:0071753 IgM immunoglobulin complex`, IgG →
  `GO:0071735 IgG immunoglobulin complex`, IgA →
  `GO:0071745 IgA immunoglobulin complex`, IgE →
  `GO:0071742 IgE immunoglobulin complex`. HLA-DR is left out on purpose:
  `GO:0042613 MHC class II protein complex` covers DP and DQ too.
- The matcher and the evaluation take `--go-complexes`; off by default.

## Literature support

Each mapping cites verified rows of
[literature/evidence.tsv](../../literature/evidence.tsv) (EV00292 to
EV00314, 8 quotes from 6 open-access papers), and the map will not load if a
cited row is missing or unverified. Every quote is an exact match in the
Europe PMC full text (`soulcap-evidence verify`, 4 Dec 2026) and is frozen in
`evidence_quote_lock.tsv`. They show that pan-αβ and pan-γδ TCR antibodies
(BMA031, IP26, B1.1) bind the assembled receptor, and that surface IgD, IgM,
IgG, IgA and IgE on B cells are membrane-bound immunoglobulin forming the
BCR, which is what the GO complexes describe. For example (PMID:36109597):

> "The BCR is composed of homodimeric membrane-bound immunoglobulin (mIg) that confers antigen specificity (IgD and IgM expressed by mature naïve B cells; IgG, IgA and IgE expressed by memory B cells and plasma cells)."

## Result

`soulcap-evaluate` with the explicit marker policy, the same inputs, with and
without `--go-complexes`. Measured against the 80 provisional mappings in
`mappings/curated_mappings.tsv`: this is agreement with proposals, not
validated accuracy.

| Provisional mappings (80) | Without GO | With GO |
|---|---:|---:|
| Target ranked 1st | 3 | 5 |
| Target in top 3 | 11 | 17 |
| Target in top 5 | 16 | 20 |
| Mean reciprocal rank | 0.108 | 0.156 |
| Target not in the matcher's index | 13 | 4 |

34 cases changed rank ([changed_cases.tsv](changed_cases.tsv)): 20 better,
5 worse, 9 newly ranked.

- **B cells gain most.** IgD and IgM now separate naive, unswitched and
  switched memory B cells: `CL:0000971 IgM memory B cell` moves from rank 33 to
  2, and four memory B cell subsets enter the top 5.
- **αβ and γδ T cells become scorable** (9 targets that were not in the index,
  e.g. `CL:0000789 alpha-beta T cell`), but rank low (184 to 308). These
  general terms carry few axioms, and CD3, which nearly every T cell row uses,
  is still withheld.
- **5 cases got worse**, by 6 to 17 places: the CD56+ γδ "NK T-like" rows
  mapped Broad to `CL:4052055 mature NK T cell, human`. TCRgd now ranks real
  γδ T cell terms above that target, which questions the Broad mapping rather
  than the GO map.

## Decision needed (David, F9)

Approve these seven token → GO mappings? If yes: switch the tokens to a GO
representation in the policy (or make `--go-complexes` the default), rerun
`soulcap-rebuild`, and the committed evaluation moves to the "with GO" column.

## Reproduce

```bash
uv run soulcap-cl-go                 # regenerate the GO table (online, Ubergraph)
uv run soulcap-cl-go --check-map     # map loads only with verified evidence
uv run soulcap-evaluate --marker-map marker_mappings/marker_protein_gene.csv --out-dir reports/evaluation-go --go-complexes
uv run soulcap-evaluate --marker-map marker_mappings/marker_protein_gene.csv --out-dir reports/evaluation-base
```

Inputs used: `data/marker_combinations.csv` SHA-256 prefix `1be4c8b9`
(Sheet synced 28 Nov 2026), `reports/cl_pro_relationships.tsv` as committed.
The evaluation JSON records the full hashes.
