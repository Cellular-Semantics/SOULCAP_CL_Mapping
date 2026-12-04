# Cell Ontology error check, 4 December 2026

For Dr. Diehl. This file covers errors outside the immune cell hierarchy
(terms not under `CL:0000738 leukocyte`). It continues the numbering of
[cl_error_check_2026-11-09.md](cl_error_check_2026-11-09.md) (E5 to E9).
Found 4 Dec 2026 with `uv run soulcap-cl-error-check`, in a manual run on
Alex's machine. The scheduled Saturday routine has not been able to report
since 9 November: it cannot push to GitHub or reach NCBI, Europe PMC or OLS4.
Its 28 November run wrote up two finds as E10 and E11, but they were never
pushed, so the numbers are reused here.

**No immune hierarchy file this run.** The checker found no new candidates
under `CL:0000738 leukocyte`: the earlier ones are all in the ledger. All five
finds below are hematopoietic or mast cell terms, which sit just outside that
hierarchy.

All checked on 4 Dec 2026 against `cl-edit.owl` on CL `master`, the term
labels, PR terms and inferred ancestors in OLS4, and each PMID in NCBI
PubMed. None is the subject of an existing obophenotype/cell-ontology issue
or PR (searched by CL ID and label).

## E10. An early T lineage precursor defined as CD127-negative, with an axiom that says CD127-positive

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

**Fix (your call):** change the axiom to `lacks_plasma_membrane_part`
`PR:000001869 interleukin-7 receptor subunit alpha`, or change the text to
CD127-positive; or split human and mouse markers.
**Confidence:** high that they conflict; low for which side is wrong.
**Related:** none found.

## E11. The common myeloid progenitor is not classified as a progenitor cell (or a myeloid cell)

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

**Fix (your call):** add `CL:0011026 progenitor cell` (and probably
`CL:0000763 myeloid cell`) as parents, or give the term a logical definition
like its sibling's.
**Confidence:** high that the hierarchy disagrees with the definition and
with its child; medium for the fix.
**Related:** open CL issues #3605 and #3606 propose obsoleting other
common myeloid progenitor subtypes; closed PR #2427 removed SubClassOf axioms
annotated `is_inferred`, which may be how this one lost its parent. Neither
is about this gap.

## E12. A megakaryocyte defined as a megakaryocyte progenitor

**Term:** `CL:0002026 CD34-negative, CD41-positive, CD42-positive megakaryocyte cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002026))

> "A megakaryocyte progenitor cell that is CD34-negative, CD41-positive and
> CD42-positive."

**Problem:** the definition says it is a `CL:0000553 megakaryocyte progenitor cell`.
The label says megakaryocyte, and the logical definition agrees with the
label: it is a `CL:0000556 megakaryocyte` that lacks
`PR:000001003 CD34 molecule` and has `PR:000009127 integrin alpha-IIb` (CD41)
and `PR:000001907 platelet glycoprotein Ib alpha chain` (CD42b). The term
also `develops from` `CL:0002023 CD34-positive, CD41-positive, CD42-positive megakaryocyte progenitor cell`,
which only makes sense if it is the mature cell. The definition cites
PMID:15232614, "FLI1 monoallelic expression combined with its hemizygous loss
underlies Paris-Trousseau/Jacobsen thrombopenia" (J Clin Invest, 2004,
[PubMed](https://pubmed.ncbi.nlm.nih.gov/15232614/)), which fits the term.

**Fix:** "A megakaryocyte that is CD34-negative, CD41-positive and
CD42-positive."
**Confidence:** high that the definition is wrong; high for the fix.
**Related:** none found.

## E13. The general metamyelocyte is defined as an eosinophil precursor

**Term:** `CL:0002192 metamyelocyte`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002192))

> "A eosinophil precursor in the granulocytic series, being a cell
> intermediate in development between a myelocyte and a band form cell. The
> nucleus becomes indented where the indentation is smaller than half the
> distance to the farthest nuclear margin; chromatin becomes coarse and
> clumped; specific granules predominate while primary granules are rare."

**Problem:** this is the general term: `CL:0000582 neutrophilic metamyelocyte`
and the basophilic and eosinophilic metamyelocytes are all its subclasses in
`cl-edit.owl`. The text looks copied from
`CL:0000773 eosinophilic metamyelocyte`, whose definition opens the same way ("A eosinophil precursor
in the granulocytic series, being a cell intermediate in development between
a eosinophilic myelocyte and a band form eosinophil"). Cited: ISBN:0721601464
and the Wikipedia page on metamyelocytes.

**Fix:** "A granulocyte precursor in the granulocytic series, ..." (rest
unchanged), or "A cell in the granulocytic series that is intermediate in
development between a myelocyte and a band form cell."
**Confidence:** high that "eosinophil" is wrong; medium-high for the wording.
**Related:** none found.

## E14. "CD25+ mast cell" is defined as a mast cell, but CL models it as a neoplastic cell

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

**Fix:** "A neoplastic cell that derives from a mast cell and is
CD25-positive." (keeping the logic as it is).
**Confidence:** high that the text and the logic disagree; medium-high for
the fix, since the logic looks deliberate.
**Related:** the term was requested in closed issue #662 and added in PR #664.

## Not reported (for the record)

- **Kept for a later run (real, not checked this time):**
  `CL:0004126 retinal ganglion cell C2 outer` ("dendritic dendritic tree",
  E10 in the unpushed 28 Nov run) and the definition of
  `CL:0002309 corticotroph` ("basophil chromphil cell of the anterior
  pitiutary gland"). This run stopped at five finds; 35 other definitions
  whose genus is missing from the inferred ancestors (mostly neurons,
  epithelial and hormone secreting cells) were not worked through.
- **Rejected:** 73 genus candidates whose genus is an inferred ancestor in
  OLS4; five where the checker read only the start of a longer genus phrase
  ("A granulocyte monocyte progenitor", "A megakaryocyte erythroid progenitor
  cell", "A basophil cell of the anterior pituitary"); and the
  `CL:0020085 sublingual gland demilune acinar cell` near-miss PMID (the cited
  PMID:3389305 is a human sublingual gland paper, as on 9 November).
- **Not in the OLS4 release yet** (skipped, not logged): four melanocyte terms
  created on CL master after the last release.

## Question

For each: file it, change the fix, or drop it? E12 and E13 are one-sentence
text fixes and could join the next batch issue. E10, E11 and E14 need your
choice of fix first.
