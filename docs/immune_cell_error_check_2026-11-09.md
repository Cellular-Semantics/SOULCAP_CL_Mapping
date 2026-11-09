# Immune cell error check, 9 November 2026

For Dr. Diehl. Companion to [cl_error_check_2026-11-09.md](cl_error_check_2026-11-09.md),
which covers errors elsewhere in CL. This file covers only the immune cell
hierarchy: terms under `CL:0000738 leukocyte`. It continues the numbering of
[immune_cell_error_check_2026-11.md](immune_cell_error_check_2026-11.md)
(I1 to I3). Found 9 Nov 2026 with `uv run soulcap-cl-error-check`, a manual
run (not the scheduled Saturday routine).

Three kinds of find: a definition that contradicts itself (I4), a marker
stated in a definition that CL's own axiom contradicts (I5, I6), and
definitions whose opening "A <cell type>" is not one of the term's parents
(I7, I8).

All checked on 9 Nov 2026 against `cl-edit.owl` on CL `master`, and the term
labels and PR terms in OLS4. None is the subject of an existing
obophenotype/cell-ontology issue or PR (searched by CL ID; related issues are
noted).

## I4. A definition that says "lacks IgG" and "IgG-positive"

**Term:** `CL:0002123 B220-low CD38-positive IgG-negative class switched memory B cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002123))

> "A B220-low CD38-positive IgG-negative memory B cell is a CD38-positive
> IgG-negative class switched memory B cell that lacks IgG on the cell surface
> with the phenotype B220-low, CD38-positive, and IgG-positive."

**Problem:** the label, the first half of the definition and "lacks IgG on the
cell surface" all say IgG-negative. The last words of the definition say
"IgG-positive". The definition cites PMID:20123131 ("Hematopoietic cell
types: prototype for a revised cell ontology", J Biomed Inform, 2011).

**Fix:** "IgG-positive" to "IgG-negative" at the end of the definition.
**Confidence:** high that the text is wrong; high for the fix.
**Related:** none found.

## I5. A metamyelocyte defined as CD13-negative, with an axiom that says CD13-positive

**Term:** `CL:0000582 neutrophilic metamyelocyte`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0000582))

> "... This cell type is integrin alpha-M-positive, CD13-negative,
> CD15-positive, CD16-positive, CD33-positive, CD24-positive, fMLP
> receptor-negative and has expression of C/EBP-a, C/EBP-e, ..."

**Axiom in `cl-edit.owl`:** the term's logical definition includes
`has plasma membrane part` `PR:000002031 aminopeptidase N`. Aminopeptidase N
is CD13, and the matcher's marker registry maps CD13 to this term.

**Problem:** the text says CD13-negative and the axiom says CD13-positive.
The definition cites PMID:10618520, PMID:12560239 and PMID:15514007 (the
first two are about neutrophil precursors and their differentiation). I did
not check which, if any, of them states the CD13 result.

**Fix (his call):** change the text to "CD13-positive", or change the axiom to
`lacks_plasma_membrane_part` `PR:000002031 aminopeptidase N`. Which side is
wrong is a biology question; I could not settle it from the definition's
sources.
**Confidence:** high that they conflict; low for which side is wrong.
**Related:** none found.

## I6. A band form neutrophil defined as CD35-negative, with an axiom that says CD35-positive

**Term:** `CL:0000560 band form neutrophil`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0000560))

> "... These cells are fMLP receptor-positive, CD11b-positive, CD35-negative,
> and CD49d-negative."

**Axiom in `cl-edit.owl`:** the logical definition includes
`has plasma membrane part` `PR:000001337 complement receptor type 1`
(CD35 is its CD name).

**Problem:** the text says CD35-negative and the axiom says CD35-positive. The
text matches a comment on its parent stage `CL:0000582 neutrophilic metamyelocyte`
("These cells are also CD35-negative ..."), so the text may have been copied
across stages. The definition cites the same three PMIDs as I5.

**Fix (his call):** as I5: either the text or the axiom.
**Confidence:** high that they conflict; low for which side is wrong.
**Related:** none found.

## I7. Two fetal gamma-delta thymocytes defined as double negative thymocytes

| Term | Definition opens | Asserted parent |
|---|---|---|
| `CL:0002218 immature dendritic epithelial T cell precursor` | "A double negative thymocyte that has a T cell receptor consisting of a gamma chain that has as part a Vgamma3 segment, and a delta chain. ..." | `CL:0002404 fetal thymocyte` |
| `CL:0002378 immature Vgamma2-positive fetal thymocyte` | "A double negative thymocyte that has a T cell receptor consisting of a gamma chain containing a Vgamma2 segment, and a delta chain. ..." | `CL:0002404 fetal thymocyte` |

**Problem:** both definitions say the cell is a `CL:0002489 double negative thymocyte`,
but neither term is under it in CL, asserted or inferred (OLS4
`hierarchicalAncestors` of each has `CL:0000893 thymocyte` and
`CL:0002404 fetal thymocyte`, but not double negative thymocyte). Neither
definition cites a PMID.

**Fix (his call):** add `CL:0002489 double negative thymocyte` as a parent of
both, or reword both definitions to "A fetal thymocyte that has ...".
**Confidence:** high that the definition and hierarchy disagree; medium for
which fix.
**Related:** none found. Same pattern as I3 (listed as "kept for a later run" in
the 3 Nov file).

## I8. A lipid-associated macrophage defined as tissue-resident, but not under tissue-resident macrophage

**Term:** `CL:4033086 lipid-associated macrophage`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:4033086))

> "A tissue-resident macrophage that is associated with lipids. ..."

**Problem:** the definition says it is a `CL:0000864 tissue-resident macrophage`.
Its asserted parent is `CL:0000235 macrophage`, and `CL:0000864` is not among
its inferred ancestors in OLS4.

**Fix (his call):** add `CL:0000864 tissue-resident macrophage` as a parent,
or reword to "A macrophage that is associated with lipids." Whether every
lipid-associated macrophage is tissue-resident is a biology question.
**Confidence:** high that they disagree; low for which fix.
**Related:** the term was requested in closed issue
[#2240](https://github.com/obophenotype/cell-ontology/issues/2240).

## Not reported (for the record)

- **Already an open issue:** `CL:0002466 small intestine serosal dendritic cell`
  is asserted CD11c-low, while its ancestor `CL:0000990 conventional dendritic cell`
  is asserted CD11c-high. This is exactly
  [#3411](https://github.com/obophenotype/cell-ontology/issues/3411) (open).

## Question

For each: file it as a CL issue, or drop it? I4 is a one-word fix. I5 to I8
need your choice of fix first.
