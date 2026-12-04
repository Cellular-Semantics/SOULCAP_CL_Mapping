# docs/

Detailed documentation. The [README](../README.md) is the short overview; these
pages hold the full detail.

| Page | Covers |
|---|---|
| [setup.md](setup.md) | Environment, MCP servers, Asta and PubMed API keys |
| [pipeline.md](pipeline.md) | Each pipeline stage and its command: sheet sync, CL→PRO axioms, candidate matching, OAK lexical search, SSSOM export, ROBOT QC |
| [marker_resolution.md](marker_resolution.md) | Token → PRO resolution rules, policies, lexical cache |
| [matching_and_evaluation.md](matching_and_evaluation.md) | Audit dashboard, matcher evaluation, regression triage and follow-up |
| [curation_principles.md](curation_principles.md) | Guidance from Dr. Diehl and Dr. Osumi-Sutherland (Sept to Oct 2026) that applies to all work: keep species-agnostic and add species-specific, species evidence rules, HLA-DR and implied markers, granular issues |
| **[decisions_for_dr_diehl.md](decisions_for_dr_diehl.md)** | **The one list of every decision Dr. Diehl has to make.** At the top, Next meeting holds only what the next meeting covers (at most three CL fixes and three immune hierarchy fixes); below it, the backlog sorted by stage: New, In between (waiting on reading or an action), Approved (Alex to file), Filed (waiting on CL), Closed. Section 6 has the full text of each CL issue draft (B1 to B7b), merged from the former `diehl_review_2026-10.md` on 26 Oct 2026 |
| **[feedback_from_dr_osumi_sutherland.md](feedback_from_dr_osumi_sutherland.md)** | **David's advice on improving the repo**, each item with the action that answers it and its status (New, Planned, In progress, Done), plus his own action items |
| [group1_ilc_species_hierarchy_proposal.md](group1_ilc_species_hierarchy_proposal.md) | Design proposal for a parallel human / mouse hierarchy under group 1 ILC and NK cell (Dr. Diehl, 2026-10-05): before/after trees, new grouping terms, terms to decide. Per-term changes in the matching [.tsv](group1_ilc_species_hierarchy_proposal.tsv) |
| [protege_ncam1_query_repro.md](protege_ncam1_query_repro.md) | Repro note for the Protégé NCAM1 (CD56) query that returned too few classes (Dr. Diehl, 2026-10-05): expected classes, likely causes, what to record |
| [b_cell_hierarchy_reference_2026-10.md](b_cell_hierarchy_reference_2026-10.md) | Reference pack for Dr. Diehl's own mature B cell / plasmablast restructure in CL (14 Oct 2026): permanent evidence links, current lineage, his design as before / after, open questions |
| [nkt_hierarchy_review_2026-10.md](nkt_hierarchy_review_2026-10.md) | Review of every term under `CL:0000814` mature NK T cell for Dr. Diehl (request D4, 14 Oct 2026): decisions needed (N1 to N12), tree, per-term findings, verified naming quotes, Option A vs Option B (CL#3664). Data in [../reports/nkt_hierarchy_2026-10.tsv](../reports/nkt_hierarchy_2026-10.tsv) |
| [cl_error_check_2026-11.md](cl_error_check_2026-11.md) | Errors found in CL terms for Dr. Diehl (item B8). Now holds E2 only (open human/mouse question); E1, E3 and E4 were fixed in CL on 2 Nov 2026 and moved to [archive/2026-11_cl_error_check_fixed/](../archive/2026-11_cl_error_check_fixed/README.md) |
| [cl_error_check_2026-12-04.md](cl_error_check_2026-12-04.md) | Errors found in CL terms outside the immune hierarchy for Dr. Diehl (item B10), found 4 Dec 2026 in a manual run (the scheduled routine could not report). E10 to E14: a marker axiom that contradicts the definition, a common myeloid progenitor missing its progenitor and myeloid parents, and three definitions whose genus disagrees with the term's logic. No immune file this run (no immune candidates) |
| [cl_error_check_2026-11-09.md](cl_error_check_2026-11-09.md) | Errors found in CL terms outside the immune hierarchy for Dr. Diehl (item B9), found 9 Nov 2026 in a manual run. E5 to E9: two marker axioms that contradict the definition, an ISBN written as a PMID, a nonexistent PMID, and misspellings in six definitions |
| [immune_cell_error_check_2026-11-09.md](immune_cell_error_check_2026-11-09.md) | Errors in the immune cell hierarchy for Dr. Diehl (item B9), found 9 Nov 2026 in a manual run, next to the general check above. I4 to I8: a self-contradicting definition, two marker conflicts, and three definitions whose genus is not a parent |
| [immune_cell_error_check_2026-11.md](immune_cell_error_check_2026-11.md) | Errors in the immune cell hierarchy (terms under `CL:0000738 leukocyte`) for Dr. Diehl, kept next to the general check above. I1 to I3: definitions that disagree with where the term sits in CL (a non-classical monocyte defined as classical, the transitional B cell, two lymph node dendritic cells). Found 3 Nov 2026 |
| [planning/](planning/) | **[Fall 2026 plan](planning/fall_2026_plan.md)** (the current plan, 10 Oct 2026); [tracker of every collaborator request](planning/2026-10_collaborator_requests.md) from the 28 Sept to 5 Oct meetings; superseded and kept for the record: the [sprint backlog](planning/fall_2026_sprint_backlog.md) and the [Sept 21 semester plan draft](planning/fall_2026_semester_plan.md). The request tracker is no longer updated after 23 Oct 2026. Dated meeting notes, briefs and prep plans are kept outside the repo, on Alex's machine |

Related specs that live at the top level: [MARKER_SYNTAX.md](../MARKER_SYNTAX.md)
(marker expression grammar) and [ROADMAP.md](../ROADMAP.md) (milestones).
File-level docs live next to the files: [mappings/](../mappings/README.md),
[marker_mappings/](../marker_mappings/README.md), [reports/](../reports/README.md).

Documentation is hand-written. Update the relevant page in the same commit as
the change it describes.
