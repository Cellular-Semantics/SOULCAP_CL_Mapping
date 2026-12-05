# Decisions for Dr. Diehl

Every decision this project needs from Dr. Diehl, in two parts:

- **[Next meeting](#next-meeting-what-to-discuss):** only what the next
  meeting covers. At most three CL fixes and three immune hierarchy fixes,
  because an hour can't cover more.
- **[Everything else](#everything-else):** the full backlog, sorted by stage.
  Nothing here is discussed until it is moved up into Next meeting.

The details and evidence stay in the linked documents; this page says what is
being decided, what has been decided, and what happens next.

Last updated: 4 December 2026 (CL errors now kept in two lists, simple and needing a decision; see R4). Next meeting with Dr. Diehl: not yet set (he
will miss the 9 November project meeting with Dr. Osumi-Sutherland because
of a faculty meeting).

## Next meeting: what to discuss

After the meeting, record each decision in the right stage under
Everything else (usually [Closed](#5-closed) or [Approved](#3-approved-to-file-or-apply)),
then refill this list from the backlog: no more than three of each kind.

### CL fixes (the next batch issue)

Small fixes for one batch issue, the route he set up on 2 November (R3): he
rechecks and files the issue, CL's bot opens the pull request, he merges it.
Ask for each: **include it in the batch?**

| # | Fix | Note |
|---|---|---|
| B7b | "NKGA2" to "NKG2A" in the label and definition of `CL:0002439 NKGA2-positive natural killer cell, mouse` | High confidence. Open CL PR #3386 would copy the typo into a new label. [Details](#b7b-nkga2-in-the-label-and-definition-of-cl0002439) |
| N8 | "NK call markers" to "NK cell markers" in the definition of `CL:0000922 type II NK T cell` | High confidence. [NKT review](nkt_hierarchy_review_2026-10.md) |
| B6b | PMID:1994922 to PMID:19949422 on `CL:0002348 CD27-low, CD11b-high natural killer cell, mouse` and `CL:0002349 CD27-high, CD11b-low natural killer cell, mouse` | He confirmed the typo on 26 Oct and said he would fix it himself; no CL pull request yet (checked 2 Nov). Batch it, or is he still doing it? [Details](#b6b-wrong-pmid-in-two-definitions) |

### Immune hierarchy fixes (I4 to I6)

Definitions that disagree with CL's own axioms or hierarchy, found 9 November
2026. Evidence in [cl_errors_simple.md](cl_errors_simple.md) (I4) and
[cl_errors_for_decision.md](cl_errors_for_decision.md) (I5, I6).
Ask for each: **file it (and with which fix), or drop it?** I7 and I8 wait in
the backlog (B9). I1 to I3 are done (section 5).

| # | Problem | Choice for him |
|---|---|---|
| I4 | `CL:0002123 B220-low CD38-positive IgG-negative class switched memory B cell` is defined as "lacks IgG" but ends "IgG-positive" | One-word fix: "IgG-positive" to "IgG-negative". High confidence |
| I5 | `CL:0000582 neutrophilic metamyelocyte` is defined CD13-negative, but its axiom says CD13-positive | Which side is wrong: the text or the axiom? |
| I6 | `CL:0000560 band form neutrophil` is defined CD35-negative, but its axiom says CD35-positive | Which side is wrong: the text or the axiom? |

Also, no discussion needed: [CL#3835](https://github.com/obophenotype/cell-ontology/issues/3835)
is fixed (PR #3836 merged) but still open. Only he or the CL editors can
close it.

## Everything else

The full backlog. The full text of each CL issue draft (B items) is in
[section 6](#6-details-of-the-cl-issue-drafts); it replaces the separate
`diehl_review_2026-10.md`, merged here on 26 October 2026.

### How items move

| Stage | Means | Who acts next |
|---|---|---|
| [1. New](#1-new-waiting-for-a-decision) | Needs his decision | Dr. Diehl |
| [2. In between](#2-in-between-waiting-on-reading-or-an-action) | He has to read or do something first, or more information is needed | Dr. Diehl, or whoever is named |
| [3. Approved](#3-approved-to-file-or-apply) | Decided; Alex files the CL issue or makes the repo change | Alex |
| [4. Filed](#4-filed-waiting-on-cl) | Filed upstream; waiting on the CL editors | CL editors |
| [5. Closed](#5-closed) | Done, dropped or superseded | Nobody |

When he decides an item, write his decision and the date in it and move it:
to **Approved** if something has to be filed or changed, or to **Closed** if
not. CL issues are filed with the `cl-upstream-issue-filing` skill, or, for
small fixes, as one batch issue that he files (R3). Nothing moves to Approved
without his decision.

**Next up for the Next meeting list, once it empties:** Q1 to Q4 (quick; Q4
is already in the abstract), M1, then N1 and N6 (they hold up CL#3663,
CL#3664 and 14 SOULCAP mappings), and how to handle D2.

### 1. New: waiting for a decision

#### Literature quotes that can't be verified automatically (raised 22 Oct 2026)

Each quote is cited in one of our docs, but the paper has no open-access full
text in Europe PMC, so `soulcap-evidence verify` can't check it word for word.
For each one: **accept** it (recorded in
[literature/quote_check_reviewed.tsv](../literature/quote_check_reviewed.tsv)),
**correct** it, or **remove** it. Until then `uv run soulcap-check-quotes`
reports it.

| # | Evidence row | Quoted in | Paper | Note |
|---|---|---|---|---|
| Q1 | EV00266 | [B1](#b1-remove-lacks-hla-dra-from-the-cd56-bright-and-cd56-dim-nk-terms) (HLA-DR); also quoted in the filed CL#3795 | Maecker HT et al. 2012, "Standardizing immunophenotyping for the Human Immunology Project" (PMID:22343568, PMC3409649) | Not in the abstract |
| Q2 | EV00268 | [B1](#b1-remove-lacks-hla-dra-from-the-cd56-bright-and-cd56-dim-nk-terms) (HLA-DR); also quoted in the filed CL#3795 | Erokhina SA et al. 2018, "HLA-DR+ NK cells are mostly characterized by less mature phenotype and high functional activity" (PMID:29363179, PMC8063572) | Not in the abstract |
| Q3 | EV00272 | [B6a](#b6a-dx5-positive-on-an-immature-mouse-nk-term) (DX5) | Riggan L et al. 2019, "True Detective: Unraveling Group 1 Innate Lymphocyte Heterogeneity" (PMID:31500958, PMC6823149) | Not in the abstract. It is B6a's only supporting quote, so decide it with B6a |
| Q4 | EV00274 | [group1_ilc_species_hierarchy_proposal.md](group1_ilc_species_hierarchy_proposal.md) line 221 | Chiossone L et al. 2009, "Maturation of mouse NK cells is a 4-stage developmental program" (PMID:19234143) | **Word for word in the PubMed abstract** |

Q5 was accepted on 26 October 2026 (section 5).

#### SOULCAP mappings

| # | Question | Detail |
|---|---|---|
| M1 | SOULCAP "CD4-/CD8- gamma/delta T cell" (`SOULCAP:SC000073`) is mapped Exact to `CL:0000803 CD4-negative CD8-negative gamma-delta intraepithelial T cell`. CL renamed the term to an intraepithelial cell; the SOULCAP type is a blood cell. Re-map (for example Broad to `CL:0000798 gamma-delta T cell`), or keep with a note? | Found by `soulcap-check-ids`, 20 Oct 2026; row 51 of [mappings/curated_mappings.tsv](../mappings/curated_mappings.tsv) |
| M2 | SOULCAP iNKT (`SOULCAP:SC000059`) and the 13 CD56+ T cell rows | Decided by N1 and N6 below (N12) |

#### CL issue drafts

Details and quotes in [section 6](#6-details-of-the-cl-issue-drafts).
File, change or drop each.

| # | Draft | Note |
|---|---|---|
| B6a | Review or remove DX5 (CD49b) positive on `CL:0002345 CD27-low, CD11b-low immature natural killer cell, mouse`; its sibling `CL:0002346 Dx5-negative, NK1.1-positive immature natural killer cell, mouse` is DX5-negative | Medium confidence; rests on Q3 |
| B6d | Galectin-1 on `CL:0002343 decidual natural killer cell, human`: use `expresses` instead of `has plasma membrane part` | Medium confidence; quote verified (EV00273) |

B7b is in [Next meeting](#cl-fixes-the-next-batch-issue).

#### Group 1 ILC species hierarchy (decisions 6 to 12)

He said "looks good" on 14 Oct 2026 and decided G7 to G10 on 26 Oct 2026
(section 5); his CL edits are D2 in section 2. These are still open.
Details in [group1_ilc_species_hierarchy_proposal.md](group1_ilc_species_hierarchy_proposal.md).
Includes B7a: moving `CL:0002442 CD94-negative, Ly49CI-negative natural killer cell, mouse`
under `CL:0002438 NK1.1-positive natural killer cell, mouse`.

| # | Question |
|---|---|
| G6 | Terms with unclear species. **Agreed 26 Oct:** liver-resident NK and hepatic pit cell stay species-agnostic. Still open: keep uterine NK and cycling NK species-agnostic; make the uterine NK definition species-neutral; move liver-resident NK's human sentences to a human child (draft C1 in [gaps.tsv](../reports/gaps.tsv))? |
| G7b | NEW:7 "uterine natural killer cell, human" (recommended): adopt? Not discussed on 26 Oct, when NEW:8 and NEW:9 were approved |
| G11 | Keep `CL:0002346 Dx5-negative, NK1.1-positive immature natural killer cell, mouse` under NK despite its overlap with ILC1? |
| G12 | Name of his new grouping term NEW:10 "CD27-positive, CD11b-positive natural killer cell, mouse". In his reasoned view, high and low amounts count as positive, so the CD27-high, CD11b-low and CD27-low, CD11b-high terms fall under it. In the literature, "CD27+CD11b+" usually means the double-positive stage only (`CL:0002347 CD27-high, CD11b-high natural killer cell, mouse`). Keep the name, or say in the definition that low levels count? Details in the [proposal](group1_ilc_species_hierarchy_proposal.md#dr-diehls-fix-for-the-cd27--cd11b-mouse-subsets-g9-g10) |

#### Mature NK T cell review (N1 to N12)

Requested 14 Oct 2026 (D4). Details and verified naming quotes in
[nkt_hierarchy_review_2026-10.md](nkt_hierarchy_review_2026-10.md).
File, change or drop each.

| # | Question |
|---|---|
| **N1** | Structure: Option A (`CL:0000814 mature NK T cell` stays the umbrella, recommended) or Option B (our CL#3664)? Option A means withdrawing CL#3664's rename in a comment |
| N2 | Add "invariant natural killer T cell", "invariant NKT cell" and "iNKT cell" as exact synonyms of `CL:0000921 type I NK T cell`; keep or change the label? |
| N3 | Add "non-classical NKT cell" (exact) and "vNKT", "T2NKT" (related) to `CL:0000922 type II NK T cell` |
| N4 | Add a CD1d element to the definition and logical definition of `CL:0000814 mature NK T cell`? |
| N5 | `CL:0020002 mucosal-associated invariant T cell, human` is inferred under NKT; N4 would fix it. If not, file separately? |
| **N6** | `CL:4052055 mature NK T cell, human`: keep as human NKT, or rename it "CD56-positive T cell, human" as our CL#3663 asks, and move it out of the NKT branch? |
| N7 | Fix the definition genus of the four type I cytokine terms (one batch issue)? |
| N8 | In [Next meeting](#cl-fixes-the-next-batch-issue) |
| N9 | Type II cytokine terms: move under activated type II NKT, or drop the CD69 / "recently activated" wording? |
| N10 | "Downregulated NK markers" in the activated terms vs their inherited CD161 axiom: leave, or settle with N4? |
| N11 | Leave the type I CD4 subsets species-agnostic (no taxon)? |
| N12 | Our mappings follow N1 and N6: iNKT to `CL:0000921 type I NK T cell` under Option A; the 13 CD56+ T cell rows depend on N6 |

#### Mature B cell / plasmablast restructure (his own CL edit)

Open questions in
[b_cell_hierarchy_reference_2026-10.md](b_cell_hierarchy_reference_2026-10.md#open-questions-for-dr-diehl).

| # | Question |
|---|---|
| P1 | Relabel `CL:0000980 plasmablast` (for example "plasmablast, CD19-positive"), or keep the label? |
| P2 | Assert the new species-agnostic plasmablast under antibody secreting cell, or rely on the reasoner? |
| P3 | SOULCAP's `PB` row (`SOULCAP:SC000025`) is CD138-, matching the axiom he is dropping. Add a note to the SOULCAP feedback list? |

#### General rules

| # | Question | Detail |
|---|---|---|
| R1 | Accept "both species" for lineage-negative markers (e.g. lacks CD14 / CD19 / CD20) on biological grounds, without a quote per species? | Request B3 in the [request tracker](planning/2026-10_collaborator_requests.md) |

R2 was answered on 2 November 2026 (section 5).

#### I3b: `CL:0002508` still has the old definition (13 Nov 2026)

`CL:0002508 langerin-negative, CD103-negative lymph node dendritic cell` has the
same problem as I3: "A dermal dendritic cell isolated from skin draining lymph
nodes that is langerin-negative, ...". Dr. Diehl only gave new wording for
`CL:0002507` on 9 Nov, so Alex left it out of CL#3861. Ask: **apply the same
rewording** ("A dendritic cell originating in the dermis and isolated from skin
draining lymph nodes that is langerin-negative, MHC-II-positive, and
CD4-negative and CD8a-negative.")? It can join the next batch. Write-up in
[cl_errors_simple.md](cl_errors_simple.md#i3b-a-lymph-node-dendritic-cell-still-defined-as-a-dermal-dendritic-cell).

#### New CL errors from the 9 November 2026 error check (B9)

A manual run of the error check found five general errors (E5 to E9) and
five immune hierarchy errors (I4 to I8). Since 4 Dec 2026 their write-ups are
in the two live lists: [cl_errors_simple.md](cl_errors_simple.md) (E5 to E9,
I4) and [cl_errors_for_decision.md](cl_errors_for_decision.md) (I5 to I8).
For each: **file** it, **change the fix**, or **drop** it. I4 to I6 are in
Next meeting; the rest wait here.

| # | Term | Error | Note |
|---|---|---|---|
| E5 | `CL:0002008 CD34-positive, CD38-positive eosinophil progenitor cell` | Defined CD45RA-negative; axiom says CD45RA-positive | The cited paper (PMID:19114669) says CD45RA-negative. High confidence |
| E6 | `CL:0002044 Kit-positive, integrin beta7-high basophil mast progenitor cell` | Label and definition say Kit-positive; axiom says it lacks Kit | Mouse term. No source paper cited. High confidence |
| E7 | `CL:0002184 basal proper cell of olfactory epithelium` | `PMID:0517223651` is a valid ISBN-10, not a PMID | Fix: `ISBN:` prefix. Which book was meant is unknown |
| E8 | `CL:4033044 deuterosomal cell` | `PMID:331922198` does not exist | Probably PMID:31922198 |
| E9 | 5 terms, from `CL:0000547 proerythroblast` | "hematopoeitic" (5 terms) and "erythropoeisis" (1) | Plain misspellings |
| I4 | `CL:0002123 B220-low CD38-positive IgG-negative class switched memory B cell` | Definition says "lacks IgG" and ends "IgG-positive" | One-word fix. High confidence |
| I5 | `CL:0000582 neutrophilic metamyelocyte` | Defined CD13-negative; axiom says CD13-positive | Which side is wrong is your call |
| I6 | `CL:0000560 band form neutrophil` | Defined CD35-negative; axiom says CD35-positive | Which side is wrong is your call |
| I7 | `CL:0002218 immature dendritic epithelial T cell precursor` and `CL:0002378 immature Vgamma2-positive fetal thymocyte` | Defined as double negative thymocytes, but not under that term | Add the parent or reword |
| I8 | `CL:4033086 lipid-associated macrophage` | Defined as tissue-resident macrophage, but not under that term | Add the parent or reword |

Also found and **not** reported: `CL:0002466 small intestine serosal dendritic cell`
(CD11c low vs high) is already open CL issue
[#3411](https://github.com/obophenotype/cell-ontology/issues/3411).

#### New CL errors from the 4 December 2026 error check (B10)

A manual run of the error check found five errors in hematopoietic and mast
cell terms (E10 to E14; E12 and E13 in
[cl_errors_simple.md](cl_errors_simple.md), E10, E11 and E14 in
[cl_errors_for_decision.md](cl_errors_for_decision.md)). None is under
`CL:0000738 leukocyte`, so there is no immune file this run. The scheduled
routine could not report on 28 November (no GitHub access, NCBI, Europe PMC
and OLS4 blocked), so this run replaces it. For each: **file** it,
**change the fix**, or **drop** it.

| # | Term | Error | Note |
|---|---|---|---|
| E10 | `CL:0002425 early T lineage precursor` | Defined CD127-negative; axiom says CD127-positive | Which side is wrong is your call; may be a human vs mouse question |
| E11 | `CL:0000049 common myeloid progenitor` | Defined as a progenitor cell, but not under progenitor cell or myeloid cell | Its child (`CL:0001059 common myeloid progenitor, CD34-positive`) and sibling are. Add parents or a logical definition |
| E12 | `CL:0002026 CD34-negative, CD41-positive, CD42-positive megakaryocyte cell` | Defined as a megakaryocyte progenitor; label and logic say megakaryocyte | Fix: "A megakaryocyte that is ...". High confidence |
| E13 | `CL:0002192 metamyelocyte` | The general term is defined as "A eosinophil precursor" | Copied from the eosinophilic one. Fix: "A granulocyte precursor ..." |
| E14 | `CL:0011023 CD25+ mast cell` | Defined as a mast cell; logic says a neoplastic cell derived from a mast cell | Reword the text to match the logic |

#### Review of the 80 proposed mappings, with Dr. Osumi-Sutherland (B11, 4 Dec 2026)

All 80 proposals in [curated_mappings.tsv](../mappings/curated_mappings.tsv)
were re-checked against CL's current PRO and GO marker axioms:
[mapping_audit_2026-12.md](../reports/mapping_audit_2026-12.md). None is
contradicted; 28 gained marker support through GO. Alex will go over all 80
with Dr. Diehl and David; literature support for each is being added to
[evidence.tsv](../literature/evidence.tsv). Decisions the audit raised:

| # | Question | Note |
|---|---|---|
| B11a | Five CD56+ gamma-delta T cell rows (SC000054 to SC000058) map Broad to `CL:4052055 mature NK T cell, human`, which sits under the alpha-beta-only `CL:0000814 mature NK T cell`. Re-map Broad to `CL:0000798 gamma-delta T cell`, or wait for repo issue #13 (rename to "CD56-positive T cell, human")? | Finding B. The three mixed CD56+ rows (SC000046 to SC000048) have the same problem in a weaker form (finding C) |
| B11b | M1 (above) is finding A of the same audit | No new question |
| B11c | Mature B (SC000029) is mapped Exact to `CL:0000785 mature B cell`, but SOULCAP's gate is CD27- only and CL's mature B cell includes memory B cells. Change to Broad? | Finding H; the only literature found qualifies the mapping |
| B11d | CD4+ T cell (SC000062) and CD8+ T cell (SC000063) include gamma-delta cells but map Broad to alpha-beta-only CL terms, which are narrower. Change to Narrow? | Finding I |
| B11e | CD4+ TCRab Temra (SC000103) is mapped Exact to the generic `CL:4030002 effector memory CD45RA-positive, alpha-beta T cell, terminally differentiated`; CL has the CD4-specific `CL:0001087 effector memory CD4-positive, alpha-beta T cell, terminally differentiated`. Re-map? | Finding J |
| B11f | T3 B cells can't be resolved without MitoTracker Green (Sanz et al. 2019), which SOULCAP's T3 gate doesn't use. Ask Kelly how T3 is meant to be gated? | Finding K |
| I10 | `CL:0000971 IgM memory B cell` is defined as an unswitched memory B cell, which CL defines as IgD-positive; this term is IgD-negative | Which wording; in [cl_errors_for_decision.md](cl_errors_for_decision.md#i10-an-igd-negative-memory-b-cell-defined-as-an-unswitched-memory-b-cell-which-cl-defines-as-igd-positive) |
| I9 | `CL:0000803 CD4-negative CD8-negative gamma-delta intraepithelial T cell` has three exact synonyms reading "CD4-positive, gamma-delta intraepithelial T lymphocyte" | Simple fix; in [cl_errors_simple.md](cl_errors_simple.md#i9-a-cd4-negative-term-with-cd4-positive-exact-synonyms). Can join the next batch issue |

#### On hold (raise when he is ready)

- Pre-NK markers on `CL:0000937 pre-natural killer cell`: move CD34/CD117/CD122 to a human child?
- **E2 species (raised 2 Nov 2026).** The markers in the definition of
  `CL:0002005 CD34-positive, CD38-positive megakaryocyte erythroid progenitor cell`
  are the human ones from the definition source (PMID:19022770, 2008), which
  lists different markers for mouse. He knows they hold for human, doesn't
  know that they fail in mouse, and doesn't want the term called human-only,
  but wants the point "captured somewhere". He asked to leave it "until
  later". CL already has a comment on the term: "Markers are associated with
  human cell type." Details in [archive/cl_errors_fixed.md](../archive/cl_errors_fixed.md#e2-a-pmid-that-does-not-exist).
- **Talk to Dr. Osumi-Sutherland about species-agnostic terms (from R2).** He
  thinks David agrees with the principles, and noted the tension between
  single-cell RNA-seq users (CL's main community now) and other CL users.
- **A human cell ontology derived from CL (from R2).** Long term: keep the
  species-agnostic terms and the human terms and leave the rest out; decide
  whether terms like "mature B cell, CD19-positive" are relabelled or at least
  get a broad synonym ("mature B cell"). A big project, to discuss with
  David and others. For now, our NK hierarchy work should support this goal.

### 2. In between: waiting on reading or an action

| # | Item | Waiting on |
|---|---|---|
| D2 | Group 1 ILC species hierarchy (G7, G8) and the CD27/CD11b mouse fix (G9, G10) in CL, made by hand by Dr. Diehl ("perhaps I should edit the ontology manually", 26 Oct). Design in the [proposal](group1_ilc_species_hierarchy_proposal.md) | Dr. Diehl. Approach (his edits only, or CL issues too) not discussed on 2 Nov; still open |
| C7 | Protégé query for "has plasma membrane part NCAM1" returned too few classes | Dr. Diehl reproducing it ([protege_ncam1_query_repro.md](protege_ncam1_query_repro.md)) |
| B2 | His reference list for the literature folder | Dr. Diehl sharing it |
| S1 | SOULCAP ID column in the SOULCAP sheet: download the sheet, add the IDs from [soulcap_entities.tsv](../mappings/soulcap_entities.tsv), return it to Kelly (agreed 20 Oct 2026) | Dr. Diehl (Fathom action item) |
| D1 | Mature B cell / plasmablast restructure in CL, made by hand in his branch, with his own CL issue | Dr. Diehl |

B6b is in [Next meeting](#cl-fixes-the-next-batch-issue).

### 3. Approved: to file or apply

| # | Item | Decided | Next step |
|---|---|---|---|
| A1 | Markers for each **new** term in the group 1 ILC proposal (NEW:1 to NEW:10) that hold for every cell of that type, with literature support. Existing terms keep their markers for now. His example: for mature NK cell, human, CD16 can't be one (CD16-positive and negative subsets), and CD56 only if no human NK cell lacks it | Requested 26 Oct 2026 | Alex: research and add to the [proposal](group1_ilc_species_hierarchy_proposal.md#next-step-markers-for-the-new-terms), with verified quotes in `literature/evidence.tsv`. "No marker found" is a valid result. Also write out NEW:10's equivalence axiom |

When an item is approved, add it here with
the decision, the date and the exact next step, for example: file with the
`cl-upstream-issue-filing` skill; change a row in
[curated_mappings.tsv](../mappings/curated_mappings.tsv); add a reviewed row to
[quote_check_reviewed.tsv](../literature/quote_check_reviewed.tsv) or
[id_check_reviewed.tsv](../reports/id_check_reviewed.tsv).

### 4. Filed: waiting on CL

| # | Item | Filed |
|---|---|---|
| B1 | Remove "lacks HLA-DRA" from `CL:0000938 CD16-negative, CD56-bright natural killer cell, human` and `CL:0000939 CD16-positive, CD56-dim natural killer cell, human` | 14 Oct 2026: [CL#3795](https://github.com/obophenotype/cell-ontology/issues/3795) (repo #27) |
| B6c | "NK1.1-positive T cell" wording in 11 mouse NK definitions | 14 Oct 2026: [CL#3794](https://github.com/obophenotype/cell-ontology/issues/3794) (repo #26) |
| — | NKT naming: [CL#3663](https://github.com/obophenotype/cell-ontology/issues/3663) and [CL#3664](https://github.com/obophenotype/cell-ontology/issues/3664) | Filed earlier; we won't comment until N1 and N6 are decided |

### 5. Closed

| # | Item | Outcome |
|---|---|---|
| B3a, B3b | Plasmablast "lacks CD138" and species child | Superseded by his own restructure (D1), 14 Oct 2026 |
| B7a | Parent of `CL:0002442 CD94-negative, Ly49CI-negative natural killer cell, mouse` | Folded into the group 1 ILC decisions (G6 to G12) |
| Q5 | Andrews DM et al. 2010 quote (EV00275, PMID:19949422) | 26 Oct 2026: accepted. He read the abstract in the meeting: "this statement here is very clear that they're calling this immature". Recorded in [quote_check_reviewed.tsv](../literature/quote_check_reviewed.tsv) |
| G7 | New group 1 ILC grouping terms | 26 Oct 2026: create both NEW:8 "group 1 innate lymphoid cell, human" and NEW:9 "…, mouse". NEW:7 is still open (G7b) |
| G8 | Two parents | 26 Oct 2026: logical definitions. Assert only the species-agnostic parent in the editor's file, with a minimal equivalence axiom per species term (for example immature natural killer cell and in taxon some Homo sapiens); the reasoner infers the species parent |
| G9 | `CL:0002349 CD27-high, CD11b-low natural killer cell, mouse` | 26 Oct 2026: move to immature NK ("many mouse papers call this immature"); its equivalence axiom changes from mature to immature. CL edit: D2 |
| G10 | Merge `CL:0002426 CD11b-positive, CD27-positive natural killer cell, mouse` with `CL:0002347 CD27-high, CD11b-high natural killer cell, mouse`? | 26 Oct 2026: no merge. New grouping term NEW:10 "CD27-positive, CD11b-positive natural killer cell, mouse"; `CL:0002426` renamed "NK1.1-positive, CD27-positive, CD11b-positive natural killer cell, mouse", because NK1.1 is found in B6-type mice but not in strains such as BALB/c. CL edit: D2; naming question: G12 |
| — | Fold his CD27/CD11b fix into the group 1 ILC proposal | Done 26 Oct 2026 ([proposal](group1_ilc_species_hierarchy_proposal.md)) |
| — | Add CD56 to `CL:0000623 natural killer cell` | Withdrawn: species-agnostic NK terms keep only lack statements |
| B8 | Three wrong or nonexistent definition PMIDs (`CL:0001023`, `CL:0002005`, `CL:0000097`) and three definition typos (E1 to E4, now in [archive/cl_errors_fixed.md](../archive/cl_errors_fixed.md)) | 2 Nov 2026: he rechecked each corrected paper in the meeting ("clearly the correct article") and filed all six as one issue, [CL#3835](https://github.com/obophenotype/cell-ontology/issues/3835). CL's bot opened [PR #3836](https://github.com/obophenotype/cell-ontology/pull/3836), which he merged the same day. E1 to E4 archived in [archive/cl_errors_fixed.md](../archive/cl_errors_fixed.md). E2's species question is on hold (section 1) |
| I1 | `CL:0002475` defined as a "classical" monocyte | 9 Nov 2026: typo, fix it ("classical" to "non-classical"). Missing references for this term and its siblings come later. Filed by Alex as [CL#3861](https://github.com/obophenotype/cell-ontology/issues/3861); bot PR [#3864](https://github.com/obophenotype/cell-ontology/pull/3864) merged 12 Nov 2026 |
| I2 | `CL:0000818 transitional stage B cell` defined as an immature B cell | 9 Nov 2026: remove "immature" ("A B cell of an intermediate stage..."); hierarchy unchanged. Fixed in the same PR #3864 |
| I3 (`CL:0002507`) | `CL:0002507 langerin-positive lymph node dendritic cell` defined as a dermal dendritic cell | 9 Nov 2026: the hierarchy is right (the cells left the dermis, so they can't be under dermal dendritic cell); reword to "A dendritic cell originating in the dermis and isolated from skin draining lymph nodes that is langerin-positive...". Fixed in the same PR #3864. Write-ups archived in [archive/cl_errors_fixed.md](../archive/cl_errors_fixed.md) |
| R2 | How to explain species-agnostic vs species-specific terms to single-cell users (request D8) | 2 Nov 2026: call them **species-agnostic terms**, not "generic terms" ("they're generic, but I think it's better to say species agnostic, because that's really what's going on"). Species-agnostic terms can still carry markers that are fundamental to the cell type across species, for example CD4-positive, alpha-beta T cell; where a marker's status outside mammals is unknown (CD19 on B cells), the marker goes on a qualified term such as "mature B cell, CD19-positive". Recorded in [curation_principles.md](curation_principles.md). Follow-ups on hold (section 1) |
| R3 | How small CL fixes get made | 2 Nov 2026: one batch issue (CL's "Typos/Bugs/Errors" template) linking our write-up, which he files after rechecking the papers; Dr. Osumi-Sutherland asks CL's bot (`@ai4c-agent please fix`) to open the pull request, and Dr. Diehl reviews and merges it. About six fixes per issue is a good size. For new error checks, focus on the immune cell hierarchy terms for now |
| R4 | How the error-check files are kept | 6 Nov 2026: each run of the error check writes its own new files (`docs/cl_error_check_<YYYY-MM-DD>.md`, `docs/immune_cell_error_check_<YYYY-MM-DD>.md`). A file is never edited once written; status goes only in this doc. Once all its errors are fixed (items he drops count as done), the whole file moves unchanged to `archive/`. Recorded in the [cl-error-check skill](../.claude/skills/cl-error-check/SKILL.md). **Replaced 4 Dec 2026 (Alex):** no more dated files or scheduled runs. Open errors live in two lists, [cl_errors_simple.md](cl_errors_simple.md) (easy fixes) and [cl_errors_for_decision.md](cl_errors_for_decision.md) (his call needed), and each item moves to [archive/cl_errors_fixed.md](../archive/cl_errors_fixed.md) once fixed or dropped. The dated files are in git history |

### 6. Details of the CL issue drafts

The full text of each CL issue draft from the October 2026 NK and plasmablast
audit, with its decision so far. Section 1 lists the ones still open. Quotes
were checked word for word against the paper's Europe PMC full text, except
Q1 to Q3 (section 1), whose papers have no open-access full text there. Full
detail is in
[reports/nk_marker_audit_2026-10.md](../reports/nk_marker_audit_2026-10.md),
[reports/plasmablast_marker_audit_2026-10.md](../reports/plasmablast_marker_audit_2026-10.md)
and the draft rows at the end of [reports/gaps.tsv](../reports/gaps.tsv).

#### Batch 1: NK and plasmablast

##### B1. Remove "lacks HLA-DRA" from the CD56-bright and CD56-dim NK terms

**Decision (14 Oct 2026):** file ("safe to remove it for now"). **Filed** 14
Oct 2026 as [CL#3795](https://github.com/obophenotype/cell-ontology/issues/3795)
(repo [#27](https://github.com/Cellular-Semantics/SOULCAP_CL_Mapping/issues/27)).

**CL IDs:** `CL:0000938` CD16-negative, CD56-bright natural killer cell, human;
`CL:0000939` CD16-positive, CD56-dim natural killer cell, human

**Change:** remove (or disable) `lacks_plasma_membrane_part` `PR:000002015`
(HLA-DRA) on both terms until a source is found. **One issue for both
terms**, because they share the same axiom, the same two definition sources
and the same evidence.

**Why:** neither definition source supports it. PMID:19796267 never mentions
HLA-DR. PMID:22343568 mentions it on NK cells only as an activation marker:

> "The similar use of HLA-DR to track activated NK cells is a possibility that
> has been less well explored, but that might be equally fruitful."
> — Maecker HT et al. 2012 (PMID:22343568)

Its Figure 2 (HIPC gating, checked 14 October 2026) splits CD14-negative,
CD20-negative cells into HLA-DR+ DCs and CD16+ NK cells. That split may be
where the axiom came from, but the NK branch is not labelled HLA-DR negative.

Resting NK cells are mostly HLA-DR negative, but not all:

> "In contrast, only 2–5.5% (median 3.5%) of fresh NK cells ex vivo expressed
> HLA-DR" — Evans JH et al. 2011 (PMID:21491418)

> "We have observed that HLA-DR expression in freshly isolated circulating NK
> cells was mostly associated with less differentiated CD56brightCD57− cells,
> although in some individuals it could also be found in terminally
> differentiated CD57+ cells." — Erokhina SA et al. 2018 (PMID:29363179)

**Confidence:** high that the axiom has no source; medium that it is wrong,
since HLA-DR+ cells are a minority (more so for CD56-dim). Attach
[nk_hladr_conflicts_2026-10.tsv](../reports/nk_hladr_conflicts_2026-10.tsv).

**Note:** the HLA-DR positive vs negative conflict Dr. Diehl described was in
his old curation spreadsheet, not in CL, so it isn't a CL issue. In CL, both
NK subset terms say "lacks HLA-DRA", and B1 covers both.

##### B3a. Drop "lacks CD138" from plasmablast

**Decision (14 Oct 2026):** folded into Dr. Diehl's own mature B cell /
plasmablast restructure (D1); not filed separately. Evidence is in his
[reference pack](b_cell_hierarchy_reference_2026-10.md).

**CL ID:** `CL:0000980` plasmablast

**Change:** remove `lacks_plasma_membrane_part` `PR:000001935` (syndecan-1 /
CD138) and "CD138-negative" from the text definition.

**Why:** contradicted in mouse and in one human scheme, and the definition
source (Jackson SM et al. 2009, PMID:19059880) does not mention CD138.

> "plasmablasts as B220+CD138+" — Marques RF et al. 2026 (PMID:42774878), mouse

> "short-lived plasmablasts (CD19+CD138++ or CD19+CD27+CD38++)"
> — Jamaluddin J et al. 2026 (PMID:41771939), human

**Confidence:** high for mouse; medium for human, where some schemes do treat
plasmablasts as CD138-low. No quote supporting "lacks CD138" was found.

##### B3b. Move plasmablast markers to a species-specific child

**Decision (14 Oct 2026):** superseded by his B cell restructure: a new
species-agnostic plasmablast, with `CL:0000980` kept as the CD19-positive (mammal)
term. The species-specific term should just be human (for example
"plasmablast, human", as in Option 1), not a "human child" or a mammal-level
child. Open questions are P1 to P3 in section 1.

**CL ID:** `CL:0000980` plasmablast (species-agnostic term keeps no markers)

**Markers to move:** CD38 high, CD27 high, lacks CD20 (with B3a, CD138 is
dropped).

> "Plasmablasts and Long-Lived Plasma Cells
> (CD19+CD20−IgD−CD27hiCD38hi/CD138+CD38+CD19−/Low)"
> — Georgopoulos C et al. 2026 (PMID:42653236), human

> "as B cells differentiate to become plasmablasts and plasma cells, CD20 is
> lost but CD19 remains, as CD38/CD138 is acquired"
> — Griffin DO & Rothstein TL 2012 (PMID:22654880), human

| | Option 1: "plasmablast, human" | Option 2: mammal-level child |
|---|---|---|
| Taxon | in taxon Homo sapiens | in taxon Mammalia |
| Evidence | All three markers supported in human | Same human quotes; **no mouse evidence found** for CD38, CD27 or CD20 on mouse plasmablasts (mouse studies gate on B220/CD138) |
| Fits | What the literature shows today | What was discussed on 5 October |

**Note for either option:** plasmablast is *already* mammal-only. Its parent
"mature B cell" sits under "B cell, CD19-positive", whose parent
`CL:0001200` is `in taxon Mammalia`. So stripping markers from the species-agnostic
term alone won't make it usable for zebrafish; the mature B cell link would
also have to change.

#### Batch 2: smaller CL fixes found during the audit

##### B6a. DX5-positive on an immature mouse NK term

**Decision:** not yet (section 1). Decide together with Q3.

**CL ID:** `CL:0002345` CD27-low, CD11b-low immature natural killer cell, mouse

**Change:** review or remove the DX5 (CD49b, `PR:000001008`) positive axiom.
Its sibling `CL:0002346` is DX5-negative.

> "Collective reports have demonstrated that iNK cells in mouse bone marrow
> and periphery can express Ly49 receptors, CD49a, CD90, TRAIL, CD69, and
> Eomes, and lack CD49b expression" — Riggan L et al. 2019 (PMID:31500958)

**Confidence:** medium. One review statement; the definition source's
abstract (PMID:19949422) doesn't mention DX5, and its full text isn't open
access.

##### B6b. Wrong PMID in two definitions

**Decision (14 Oct 2026):** waiting. "Probably a typo", but Dr. Diehl will
read both papers first (section 2).

**Decision (26 Oct 2026):** confirmed typo; 19949422 is the intended paper
("as a minimum, we have to fix that PubMed ID"). He thinks the digit was
dropped when the PMID was typed in by hand. He will edit CL himself. By
email on 30 Oct 2026: fix both terms. Whether Alex also files a CL issue is
to be discussed on 2 Nov 2026 (section 2).

**CL IDs:** `CL:0002348` CD27-low, CD11b-high natural killer cell, mouse;
`CL:0002349` CD27-high, CD11b-low natural killer cell, mouse

**Change:** both cite PMID:1994922, which is an unrelated 1991 paper (Liang
MH, pulmonary venoocclusive disease). Probably a typo for PMID:19949422
(Andrews DM 2010, mouse NK ontogeny), which `CL:0002345` and `CL:0002347` cite.

**Confidence:** high that the PMID is wrong; medium that 19949422 is the
intended one.

**Papers to review** (looked up in Europe PMC, 14 October 2026; neither is
open access there):

- PMID:1994922, cited now: Liang MH et al. 1991, "Fatal pulmonary
  venoocclusive disease secondary to a generalized venulopathy", Arthritis
  Rheum. [PubMed](https://pubmed.ncbi.nlm.nih.gov/1994922/) ·
  [Europe PMC](https://europepmc.org/article/MED/1994922) ·
  [DOI](https://doi.org/10.1002/art.1780340217)
- PMID:19949422, probably intended: Andrews DM, Smyth MJ 2010, "A potential
  role for RAG-1 in NK cell development revealed by analysis of NK cells
  during ontogeny", Immunol Cell Biol.
  [PubMed](https://pubmed.ncbi.nlm.nih.gov/19949422/) ·
  [Europe PMC](https://europepmc.org/article/MED/19949422) ·
  [DOI](https://doi.org/10.1038/icb.2009.94)

##### B6c. "NK1.1-positive T cell" in 11 NK definitions

**Decision (14 Oct 2026):** file, and fix every affected NK term. **Filed**
14 Oct 2026 as [CL#3794](https://github.com/obophenotype/cell-ontology/issues/3794)
(repo [#26](https://github.com/Cellular-Semantics/SOULCAP_CL_Mapping/issues/26)).

**CL IDs:** `CL:0002439` to `CL:0002449` (Ly49, CD94 and NKG2A subsets of
NK cells, mouse; full list in
[nk_t_cell_wording_2026-10.tsv](../reports/nk_t_cell_wording_2026-10.tsv))

**Change:** their definitions read "A NK1.1-positive T cell that is …", but
they are NK cells (all are subclasses of `CL:0000623` natural killer cell).
Change to "A NK1.1-positive natural killer cell that is …".

**Confidence:** high (wording error, no literature needed).

##### B6d. Galectin-1 on decidual NK: wrong relation

**Decision:** not yet (section 1).

**CL ID:** `CL:0002343` decidual natural killer cell, human

**Change:** galectin-1 (`PR:000009766`) is asserted as `has plasma membrane
part`. Use `expresses` instead.

> "two secreted proteins, galectin-1 and progestagen-associated protein 14,
> known to have immunomodulatory functions, were selectively expressed in dNK
> cells" — Koopman LA et al. 2003 (PMID:14568979), the definition source

**Confidence:** medium. Expression is clearly supported; membrane
localisation just isn't shown.

#### Batch 3: found 14 October while checking B6c

##### B7a. Asserted parent of `CL:0002442`

**Decision (15 Oct 2026):** part of the group 1 ILC proposal (G6 to G11), not
a separate decision.
[group1_ilc_species_hierarchy_proposal.md](group1_ilc_species_hierarchy_proposal.md)
already moves `CL:0002442` under `CL:0002438`.

**CL ID:** `CL:0002442` CD94-negative, Ly49CI-negative natural killer cell,
mouse

**Change:** it is asserted directly under `CL:0000623` natural killer cell,
while its sibling subset terms are under `CL:0002438` NK1.1-positive natural
killer cell, mouse. Should `CL:0002438` be its asserted parent?

##### B7b. "NKGA2" in the label and definition of `CL:0002439`

**Decision:** not yet (section 1).

**CL ID:** `CL:0002439` NKGA2-positive natural killer cell, mouse

**Change:** fix the label and the text definition together:

| | Current | Proposed |
|---|---|---|
| Label | NKGA2-positive natural killer cell, mouse | NKG2A-positive natural killer cell, mouse (old label kept as a synonym) |
| Definition | A NK1.1-positive T cell that is NKGA2-positive. | A NK1.1-positive natural killer cell that is NKG2A-positive. |

The proposed definition also includes the B6c fix ("T cell" to "natural
killer cell"). The marker in the logical definition is `PR:000002023`
NKG2-A/NKG2-B type II integral membrane protein, whose exact synonyms in PRO
include "NKG2A" (OLS4, 14 October 2026), so "NKGA2" looks like a
transposition typo. Dr. Osumi-Sutherland's open CL PR #3386 relabels this
term to "NKGA2-positive natural killer cell (Mmus)", which carries the typo
into the new label.

#### On hold

- **Pre-NK markers** (`CL:0000937`, CD34/CD117/CD122). In mouse, the earliest
  pre-NK "does not express IL-2Rβ (CD122)" (Fathman JW et al. 2011,
  PMID:21931117). Should these move to a human child, as for plasmablast?
- **Withdrawn:** our old draft to *add* CD56 to species-agnostic NK (`CL:0000623`).
  It conflicts with his rule that species-agnostic NK terms keep only lack statements.
