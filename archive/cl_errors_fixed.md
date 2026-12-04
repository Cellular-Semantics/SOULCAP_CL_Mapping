# CL errors: fixed or dropped

CL errors from [docs/cl_errors_simple.md](../docs/cl_errors_simple.md) and
[docs/cl_errors_for_decision.md](../docs/cl_errors_for_decision.md) that the
Cell Ontology has fixed, or that Dr. Diehl dropped. Each item is moved here
unchanged once it is done, with a status line saying how it was fixed. The
text describes CL as it was before the fix.

Until 4 Dec 2026 the errors were written up in dated files
(`docs/cl_error_check_<date>.md` and `docs/immune_cell_error_check_<date>.md`)
and archived in `archive/2026-11_cl_error_check_fixed/` and
`archive/2026-11_immune_cell_error_check_fixed/`. Their fixed items are below;
the old files are in git history.

## Simple fixes

### E1. A heart paper cited for a myeloid progenitor

**Status: fixed in CL.** Filed by Dr. Diehl as
[obophenotype/cell-ontology#3835](https://github.com/obophenotype/cell-ontology/issues/3835);
fixed by [PR #3836](https://github.com/obophenotype/cell-ontology/pull/3836),
merged into CL `master` by Dr. Diehl on 2 Nov 2026.

**Term:** `CL:0001023 Kit-positive, CD34-positive common myeloid progenitor`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0001023))

> "A common myeloid progenitor that is Kit-positive and CD34-positive,
> Il7ra-negative, and is SCA1-low and Fcgr2-low and Fcgr3-low."

**Cited:** PMID:1261582, "Initial vectors of ventricular premature beats and
anterior fascicular conduction defects." Eur J Cardiol, 1976.
([PubMed](https://pubmed.ncbi.nlm.nih.gov/1261582/))

**Probably meant:** PMID:12615892, "Biology of hematopoietic stem cells and
progenitors: implications for clinical application." Annu Rev Immunol, 2003.
([PubMed](https://pubmed.ncbi.nlm.nih.gov/12615892/)) Remove the "9" from
12615892 and you get 1261582. Sibling progenitor terms cite 12615892, for
example `CL:0002006 Kit-positive, CD34-negative megakaryocyte erythroid progenitor cell`.

**Fix:** replace with PMID:12615892, or remove it.
**Confidence:** high that it is wrong; medium for the intended paper.

### E2. A PMID that does not exist

**Status: fixed in CL** by the same
[PR #3836](https://github.com/obophenotype/cell-ontology/pull/3836) (merged
2 Nov 2026). Dr. Diehl checked PMID:19022770 in the 2 Nov meeting and agreed
it is the right paper. His human/mouse question about this term's markers is
not an error and stays on hold in
[decisions_for_dr_diehl.md](../docs/decisions_for_dr_diehl.md#on-hold-raise-when-he-is-ready).

**Term:** `CL:0002005 CD34-positive, CD38-positive megakaryocyte erythroid progenitor cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002005))

> "A megakaryocyte erythroid progenitor cell is CD34-positive, CD38-positive
> and is IL3-receptor alpha-negative and CD45RA-negative."

**Cited:** PMID:12615892 and **PMID:190227700**. The second has 9 digits;
PubMed returns "cannot get document summary".

**Meant:** PMID:19022770 (one trailing 0 too many), "Establishment of a normal
hematopoietic and leukemia stem cell hierarchy." Cold Spring Harb Symp Quant
Biol, 2008. ([PubMed](https://pubmed.ncbi.nlm.nih.gov/19022770/)) Its sibling
`CL:0002006` and the matching `CL:0002001 CD34-positive, CD38-positive granulocyte monocyte progenitor`
cite exactly PMID:12615892 + PMID:19022770.

**Fix:** 190227700 to 19022770.
**Confidence:** high.

### E3. A PMID that does not exist, on mast cell

**Status: fixed in CL** by the same
[PR #3836](https://github.com/obophenotype/cell-ontology/pull/3836) (merged
2 Nov 2026).

**Term:** `CL:0000097 mast cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0000097))

**Cited (one of 12 definition references):** **PMID:212366338**. 9 digits;
PubMed returns "cannot get document summary".

**Probably meant:** PMID:21236338 (the 6 doubled), "Mast cell transcription
factors--regulators of cell fate and phenotype." Biochim Biophys Acta, 2012.
([PubMed](https://pubmed.ncbi.nlm.nih.gov/21236338/)) `CL:0000767 basophil`
already cites PMID:21236338.

**Fix:** 212366338 to 21236338.
**Confidence:** high that it is invalid; medium-high for the intended paper.

### E4. Typos in three definitions

**Status: fixed in CL** by the same
[PR #3836](https://github.com/obophenotype/cell-ontology/pull/3836) (merged
2 Nov 2026).

| Term | Text now | Should read |
|---|---|---|
| `CL:0000959 T2 B cell` | "surface IgD-postive" | "surface IgD-positive" |
| `CL:0001020 mature CD8-alpha-low Langerhans cell` | "a CD8-alpha-low Langerhans cell that that is CD80-high" | "that is" |
| `CL:0011024 double negative T regulatory cell` | "CD8-negative, that that are present in the periphery" | "that are" |

**Confidence:** high.

### I1. A non-classical monocyte defined as a classical monocyte

**Status: fixed in CL.** Dr. Diehl confirmed the fix on 9 Nov 2026. Filed by
Alex Grover as
[obophenotype/cell-ontology#3861](https://github.com/obophenotype/cell-ontology/issues/3861);
fixed by [PR #3864](https://github.com/obophenotype/cell-ontology/pull/3864),
merged 12 Nov 2026: "classical" to "non-classical".

**Term:** `CL:0002475 lymphoid MHC-II-negative non-classical monocyte`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002475))

> "A MHC-II-negative classical monocyte located in lymphoid tissue that is
> F4/80-positive, CD11c-intermediate, and CD11b-high."

**Problem:** the label, the asserted parent and the logical definition all
say non-classical: its parent is
`CL:0002471 MHC-II-negative non-classical monocyte`. The text definition
says it is a `CL:0002469 MHC-II-negative classical monocyte`, a different
branch. The definition cites no PMID.

**Fix:** "A MHC-II-negative classical monocyte" to "A MHC-II-negative
non-classical monocyte".
**Confidence:** high that the text is wrong; high for the fix.
**Related:** issue [#3145](https://github.com/obophenotype/cell-ontology/issues/3145) (closed) lists this term only for its mouse taxon
constraint.

## Decisions

### I2. A transitional B cell that is, and develops from, an immature B cell

**Status: fixed in CL.** Dr. Diehl chose on 9 Nov 2026 to remove "immature"
from the start of the definition ("A B cell of an intermediate stage...") and
keep the hierarchy. Filed as
[obophenotype/cell-ontology#3861](https://github.com/obophenotype/cell-ontology/issues/3861);
fixed by [PR #3864](https://github.com/obophenotype/cell-ontology/pull/3864),
merged 12 Nov 2026.

**Term:** `CL:0000818 transitional stage B cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0000818))

> "An immature B cell of an intermediate stage between the pre-B cell stage
> and the mature naive stage with the phenotype surface IgM-positive and
> CD19-positive, and are subject to the process of B cell selection. ..."

**Problem:** the definition says it is an `CL:0000816 immature B cell`, but
it is not under immature B cell in CL. Its only parent is
`CL:0001201 B cell, CD19-positive`, and CL instead asserts that it
*develops from* an immature B cell (`RO:0002202 develops from`). A cell type
can't sensibly be both a kind of immature B cell and something that develops
from one, so either the definition or the hierarchy needs to change.

**Fix (his call):** either reword the definition to "A B cell of an
intermediate stage between the immature B cell and mature naive stages ...",
or add `CL:0000816 immature B cell` as a parent and drop the develops-from
axiom.
**Confidence:** high that they are inconsistent; which fix is right is a
biology question for Dr. Diehl.
**Related:** open issue [#3164](https://github.com/obophenotype/cell-ontology/issues/3164) ("Add CD27 lacks to transitional B cell")
discusses this term's markers and label, not its parent.

### I3. A lymph node dendritic cell defined as a dermal dendritic cell (`CL:0002507`)

**Status: fixed in CL for `CL:0002507`.** Dr. Diehl decided on 9 Nov 2026
that the hierarchy is right (the cells have left the dermis, so they can't be
under dermal dendritic cell) and chose the rewording "A dendritic cell
originating in the dermis and isolated from skin draining lymph nodes that is
langerin-positive, ...". Filed as
[obophenotype/cell-ontology#3861](https://github.com/obophenotype/cell-ontology/issues/3861);
fixed by [PR #3864](https://github.com/obophenotype/cell-ontology/pull/3864),
merged 12 Nov 2026. The second term, `CL:0002508`, was left out of that issue
and is still open as I3b in
[cl_errors_simple.md](../docs/cl_errors_simple.md).

| Term | Definition opens | Asserted parent |
|---|---|---|
| `CL:0002507 langerin-positive lymph node dendritic cell` | "A dermal dendritic cell isolated from skin draining lymph nodes that is langerin-positive, ..." | `CL:0000990 conventional dendritic cell` |
| `CL:0002508 langerin-negative, CD103-negative lymph node dendritic cell` | "A dermal dendritic cell isolated from skin draining lymph nodes that is langerin-negative, ..." | `CL:0000990 conventional dendritic cell` |

**Problem:** both definitions say the cell is a
`CL:0001006 dermal dendritic cell`, but neither term is under dermal
dendritic cell in CL, asserted or inferred. Neither definition cites a
PMID.

**Fix (his call):** add `CL:0001006 dermal dendritic cell` as a parent of
both (they are dermal DCs that migrated to the lymph node), or reword both
definitions to "A conventional dendritic cell found in skin-draining lymph
nodes ...".
**Confidence:** high that they are inconsistent; medium for which fix.
**Related:** open issue [#3499](https://github.com/obophenotype/cell-ontology/issues/3499) lists both terms for taxon constraints only.
