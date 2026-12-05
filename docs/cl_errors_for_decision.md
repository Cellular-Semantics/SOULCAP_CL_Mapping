# CL errors: decisions needed

For Dr. Diehl. Errors in Cell Ontology terms where something is clearly
inconsistent, but the right fix is a biology or modelling choice: which of
two conflicting statements is wrong, whether a term needs a new parent or a
reworded definition, or whether a species difference explains it. For each:
**which fix, or drop it?** Once he has chosen, the item can join a batch
issue like the simple ones.

Easy fixes that need no choice are in
[cl_errors_simple.md](cl_errors_simple.md). Once an item is fixed in CL (or he
drops it), its section moves unchanged to the "Decisions" section of
[archive/cl_errors_fixed.md](../archive/cl_errors_fixed.md), with the fix he
chose.

Numbers are permanent: I for terms under `CL:0000738 leukocyte` (the immune
cell hierarchy), E for the rest. New finds take the next free number in
either series.

Every item was checked against `cl-edit.owl` on CL `master`, the term labels,
PR terms and inferred ancestors in OLS4 when it was found (dates below). All
were still present on CL `master` on 4 Dec 2026. None is the subject of an
existing obophenotype/cell-ontology issue or PR unless noted.

| # | Term | Conflict | Choice |
|---|---|---|---|
| I5 | `CL:0000582 neutrophilic metamyelocyte` | Text CD13-negative, axiom CD13-positive | Fix the text or the axiom |
| I6 | `CL:0000560 band form neutrophil` | Text CD35-negative, axiom CD35-positive | Fix the text or the axiom |
| I7 | `CL:0002218 immature dendritic epithelial T cell precursor`, `CL:0002378 immature Vgamma2-positive fetal thymocyte` | Defined as double negative thymocytes, not under that term | Add the parent or reword |
| I8 | `CL:4033086 lipid-associated macrophage` | Defined as tissue-resident, not under that term | Add the parent or reword |
| I10 | `CL:0000971 IgM memory B cell` | Defined as an unswitched memory B cell, which CL defines as IgD-positive; this term is IgD-negative | Reword the definition, or change what "unswitched" means in CL |
| E10 | `CL:0002425 early T lineage precursor` | Text CD127-negative, axiom CD127-positive | Fix the text or the axiom, or split by species |
| E11 | `CL:0000049 common myeloid progenitor` | Defined as a progenitor cell, not under progenitor cell or myeloid cell | Add parents or a logical definition |
| E14 | `CL:0011023 CD25+ mast cell` | Text says mast cell, logic says neoplastic cell | Reword the text to match the logic, or change the logic |

## Immune cell hierarchy

### I5. A metamyelocyte defined as CD13-negative, with an axiom that says CD13-positive

Found 9 Nov 2026.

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

### I6. A band form neutrophil defined as CD35-negative, with an axiom that says CD35-positive

Found 9 Nov 2026.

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

### I7. Two fetal gamma-delta thymocytes defined as double negative thymocytes

Found 9 Nov 2026.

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
**Related:** none found. Same pattern as I3.

### I8. A lipid-associated macrophage defined as tissue-resident, but not under tissue-resident macrophage

Found 9 Nov 2026.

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

### I10. An IgD-negative memory B cell defined as an unswitched memory B cell, which CL defines as IgD-positive

Found 4 Dec 2026, while adding literature support for SOULCAP's IgM-only
memory B cell mapping.

**Term:** `CL:0000971 IgM memory B cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0000971))

> "An IgM memory B cell is an unswitched memory B cell with the phenotype
> IgM-positive and IgD-negative."

**Problem:** the definition says it is a
`CL:0000970 unswitched memory B cell`, but CL defines that term as "a memory
B cell that has the phenotype IgM-positive, IgD-positive, CD27-positive, ..."
and its logical definition requires IgD. This term's own logical definition
is a `CL:0000787 memory B cell` that lacks IgD
(`GO:0071738 IgD immunoglobulin complex`) and has IgM
(`GO:0071753 IgM immunoglobulin complex`), so it can't be under unswitched
memory B cell, and it isn't: OLS4's inferred ancestors include
`CL:0001053 IgD-negative memory B cell` and memory B cell, not unswitched
memory B cell. The text and the hierarchy disagree, the same pattern as I2.
In the literature, IgD- IgM+ CD27+ cells are called "IgM-only (pre-switch
memory cells)" (Sanz et al. 2019, PMID:31681331), i.e. unswitched in the
broad sense but not in CL's IgD+ sense.

**Fix (his call):** reword to "An IgM memory B cell is a memory B cell with
the phenotype IgM-positive and IgD-negative." (keeps the logic), or decide
that CL's "unswitched memory B cell" should not require IgD (a bigger change:
it would move this term, and the HIPC 'IgD+ memory B cell' comment on
`CL:0000970` would need a new home).
**Confidence:** high that the text and the hierarchy disagree; medium-high
for the rewording.
**Related:** none found (searched obophenotype/cell-ontology issues for the
CL ID, 4 Dec 2026).

## Rest of CL

### E10. An early T lineage precursor defined as CD127-negative, with an axiom that says CD127-positive

Found 4 Dec 2026.

**Term:** `CL:0002425 early T lineage precursor`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002425))

> "A pro-T cell that is lin-negative, CD25-negative, CD127-negative,
> CD44-positive and kit-positive."

**Axiom in `cl-edit.owl`:** the logical definition includes
`has plasma membrane part`
`PR:000001869 interleukin-7 receptor subunit alpha` (CD127). The other marker
axioms agree with the text: `lacks_plasma_membrane_part`
`PR:000001380 interleukin-2 receptor subunit alpha` (CD25), and
`has plasma membrane part` `PR:000001307 CD44 molecule` and
`PR:000002065 mast/stem cell growth factor receptor` (Kit).

**Cited:** PMID:16551251, "Development of human lymphoid cells" (Annu Rev
Immunol, 2006, [PubMed](https://pubmed.ncbi.nlm.nih.gov/16551251/)), and
the ImmGen site. CL's comment on the term lists human ETP markers
("CD34-high, CD38-low, CD45RA-positive, ...").

**Problem:** the text says CD127-negative and the axiom says CD127-positive.
The text's marker set (CD25-negative, CD44-positive, Kit-positive) reads like
a mouse gating, while the cited paper is about human cells, so this may be a
species question as well as a typo. I did not check which paper states the
CD127 result.

**Fix (his call):** change the axiom to `lacks_plasma_membrane_part`
`PR:000001869 interleukin-7 receptor subunit alpha`, or change the text to
CD127-positive; or split human and mouse markers.
**Confidence:** high that they conflict; low for which side is wrong.
**Related:** none found.

### E11. The common myeloid progenitor is not classified as a progenitor cell (or a myeloid cell)

Found 4 Dec 2026.

**Term:** `CL:0000049 common myeloid progenitor`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0000049))

> "A progenitor cell committed to myeloid lineage, including the
> megakaryocyte and erythroid lineages."

**Problem:** the definition says it is a `CL:0011026 progenitor cell`, but
neither that term nor `CL:0000763 myeloid cell` is among its ancestors in
OLS4. Its ancestors are only `CL:0002032 hematopoietic oligopotent progenitor cell`,
`CL:0008001 hematopoietic precursor cell` and `CL:0000988 hematopoietic cell`.
Two related terms are classified correctly:
- its sibling `CL:0000050 megakaryocyte-erythroid progenitor cell`, with the
  same asserted parent, has both `CL:0011026 progenitor cell` and
  `CL:0000763 myeloid cell` as ancestors (through its logical definition);
- its own child `CL:0001059 common myeloid progenitor, CD34-positive` is
  under `CL:0011026 progenitor cell`.

So the child is a progenitor cell but the parent is not. In `cl-edit.owl` the
only parent axiom is `SubClassOf(obo:CL_0000049 obo:CL_0002032)`, annotated
`is_inferred "true"`, and the term has no logical definition.

**Fix (his call):** add `CL:0011026 progenitor cell` (and probably
`CL:0000763 myeloid cell`) as parents, or give the term a logical definition
like its sibling's.
**Confidence:** high that the hierarchy disagrees with the definition and
with its child; medium for the fix.
**Related:** open CL issues #3605 and #3606 propose obsoleting other
common myeloid progenitor subtypes; closed PR #2427 removed SubClassOf axioms
annotated `is_inferred`, which may be how this one lost its parent. Neither
is about this gap.

### E14. "CD25+ mast cell" is defined as a mast cell, but CL models it as a neoplastic cell

Found 4 Dec 2026.

**Term:** `CL:0011023 CD25+ mast cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0011023))

> "A mast cell that is CD25+."

**Axioms in `cl-edit.owl`:** the logical definition is a
`CL:0001063 neoplastic cell` that `derives from` (RO:0001000)
`CL:0000097 mast cell` and has plasma membrane part
`PR:000001380 interleukin-2 receptor subunit alpha` (CD25). Its only asserted
parent is `CL:0001063 neoplastic cell`, so it is not under mast cell or
leukocyte. CL's comment agrees with the logic: "Mast cells do not normally
express CD25, but neoplastic mast cells may be CD25-positive."

**Problem:** the text definition calls it a mast cell; the logic, the parent
and the comment all say it is a neoplastic cell derived from a mast cell.

**Fix (his call):** "A neoplastic cell that derives from a mast cell and is
CD25-positive." (keeping the logic as it is).
**Confidence:** high that the text and the logic disagree; medium-high for
the fix, since the logic looks deliberate.
**Related:** the term was requested in closed issue #662 and added in PR #664.
