# CL errors: simple fixes

For Dr. Diehl. Errors in Cell Ontology terms that are easy to fix and need
no biology decision: wrong or nonexistent PMIDs, typos, wording slips, and
marker axioms that contradict a label and definition that agree with each
other. These can go straight into the next batch issue (route R3: he rechecks
and files, CL's bot opens the pull request, he merges it).

Errors that need his call on what the fix should be are in
[cl_errors_for_decision.md](cl_errors_for_decision.md). Once an item is fixed
in CL (or he drops it), its section moves unchanged to the "Simple fixes"
section of [archive/cl_errors_fixed.md](../archive/cl_errors_fixed.md).

Numbers are permanent: I for terms under `CL:0000738 leukocyte` (the immune
cell hierarchy), E for the rest. New finds take the next free number in
either series.

Every item was checked against `cl-edit.owl` on CL `master`, the term labels
in OLS4, and each PMID in NCBI PubMed or Europe PMC when it was found (dates
below). All were still present on CL `master` on 4 Dec 2026. None is the
subject of an existing obophenotype/cell-ontology issue or PR unless noted.

| # | Term | Fix | Confidence |
|---|---|---|---|
| E7 | `CL:0002184 basal proper cell of olfactory epithelium` | `PMID:0517223651` is an ISBN: write it as `ISBN:` | High it's wrong; medium for which book |
| E8 | `CL:4033044 deuterosomal cell` | PMID:331922198 to PMID:31922198 | High |
| E9 | `CL:0000547 proerythroblast` and four more | "hematopoeitic" and "erythropoeisis" misspelt | High |
| I3b | `CL:0002508 langerin-negative, CD103-negative lymph node dendritic cell` | Same rewording he chose for `CL:0002507` | High |
| I4 | `CL:0002123 B220-low CD38-positive IgG-negative class switched memory B cell` | "IgG-positive" to "IgG-negative" | High |
| E12 | `CL:0002026 CD34-negative, CD41-positive, CD42-positive megakaryocyte cell` | "A megakaryocyte progenitor cell" to "A megakaryocyte" | High |
| E13 | `CL:0002192 metamyelocyte` | "A eosinophil precursor" to "A granulocyte precursor" | High it's wrong; medium-high for the wording |
| E5 | `CL:0002008 CD34-positive, CD38-positive eosinophil progenitor cell` | CD45RA axiom to "lacks", as the cited paper says | High |
| E6 | `CL:0002044 Kit-positive, integrin beta7-high basophil mast progenitor cell` | Kit axiom to "has", as label and definition say | High it's wrong; medium for the fix |
| I9 | `CL:0000803 CD4-negative CD8-negative gamma-delta intraepithelial T cell` | Three exact synonyms say "CD4-positive": make them "CD4-negative, CD8-negative" | High it's wrong; medium-high for the wording |

## Wrong or nonexistent PMIDs

### E7. An ISBN written as a PMID

Found 9 Nov 2026.

**Term:** `CL:0002184 basal proper cell of olfactory epithelium`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002184))

**Cited in the definition's xrefs:** `PMID:0517223651` and PMID:11891623
("Neural regeneration and the peripheral olfactory system", Anat Rec, 2002).

**Problem:** `0517223651` is not a PMID (PubMed and Europe PMC have no record,
and PMIDs have no leading zero). It is a valid ISBN-10: the checksum works
(weighted digit sum 165, divisible by 11), and Open Library lists it as the
ISBN of "Anatomy, descriptive and surgical" by Henry Gray (Bounty Books).
CL elsewhere writes ISBNs as `ISBN:`.

**Fix:** change the prefix to `ISBN:0517223651`, if the curators agree that
this book is the intended source; otherwise remove it.
**Confidence:** high that `PMID:` is wrong; medium for the fix, because I
cannot tell from the term which book was meant.
**Related:** open issues #3694, #3697 and #3700 are about basal cells in
general, not about this xref.

### E8. A nonexistent PMID on the deuterosomal cell

Found 9 Nov 2026.

**Term:** `CL:4033044 deuterosomal cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:4033044))

> "An epithelial cell part of respiratory tract epithelium that is a precursor
> of a multi-ciliated cell. ..."

**Cited:** `PMID:331922198` (in the definition's xrefs and in the term's
comment annotation). It has 9 digits; PubMed returns "cannot get document
summary" and Europe PMC has no record.

**Meant:** PMID:31922198, "Using single-cell RNA sequencing to unravel cell
lineage relationships in the respiratory tract", Biochem Soc Trans, 2020
([PubMed](https://pubmed.ncbi.nlm.nih.gov/31922198/)). It is 331922198 with
the first 3 doubled, and its abstract mentions deuterosomal cells and
multiciliated cells.

**Fix:** 331922198 to 31922198, in both places.
**Confidence:** high that the PMID is wrong; medium-high for the fix (I read
the abstract, not the full text).
**Related:** none found. Same pattern as B6b and E1 to E3: a PMID typed in by
hand with a digit added.

## Typos

### E9. "hematopoeitic" in five definitions, and "erythropoeisis" in one

Found 9 Nov 2026.

| Term | Text |
|---|---|
| `CL:0000547 proerythroblast` | "... lacks hematopoeitic lineage markers." and "... the stage of erythropoeisis ..." |
| `CL:0000549 basophilic erythroblast` | "hematopoeitic" |
| `CL:0000550 polychromatophilic erythroblast` | "hematopoeitic" |
| `CL:0001060 hematopoietic oligopotent progenitor cell, lineage-negative` | "hematopoeitic" |
| `CL:0002246 peripheral blood stem cell` | "hematopoeitic" |

**Fix:** "hematopoeitic" to "hematopoietic" in all five; "erythropoeisis" to
"erythropoiesis" in `CL:0000547`. Both are plain misspellings.
**Confidence:** high. Found by searching all of `cl-edit.owl`: these are the
only definitions with either spelling.
**Related:** none found.

## Wording slips in definitions

### I3b. A lymph node dendritic cell still defined as a dermal dendritic cell

Found 3 Nov 2026 (the second half of I3; the first half, `CL:0002507`, is
fixed and archived).

**Term:** `CL:0002508 langerin-negative, CD103-negative lymph node dendritic cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002508))

> "A dermal dendritic cell isolated from skin draining lymph nodes that is
> langerin-negative, ..."

**Problem:** the definition says the cell is a
`CL:0001006 dermal dendritic cell`, but the term is not under dermal
dendritic cell in CL, asserted or inferred; its asserted parent is
`CL:0000990 conventional dendritic cell`. The definition cites no PMID.

**Fix:** the wording Dr. Diehl chose for its sibling `CL:0002507` on 9 Nov
2026 (fixed in CL PR #3864): "A dendritic cell originating in the dermis and
isolated from skin draining lymph nodes that is langerin-negative,
MHC-II-positive, and CD4-negative and CD8a-negative." He decided the
hierarchy is right (the cells have left the dermis). It was left out of
CL#3861 only because he gave the new wording for `CL:0002507` alone.
**Confidence:** high.
**Related:** open issue [#3499](https://github.com/obophenotype/cell-ontology/issues/3499)
lists the term for taxon constraints only.

### I4. A definition that says "lacks IgG" and "IgG-positive"

Found 9 Nov 2026.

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

### E12. A megakaryocyte defined as a megakaryocyte progenitor

Found 4 Dec 2026.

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

### E13. The general metamyelocyte is defined as an eosinophil precursor

Found 4 Dec 2026.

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

## Marker axioms that contradict the label and definition

### E5. An eosinophil progenitor defined as CD45RA-negative, with an axiom that says CD45RA-positive

Found 9 Nov 2026.

**Term:** `CL:0002008 CD34-positive, CD38-positive eosinophil progenitor cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002008))

> "A lineage marker-negative, CD34-positive, CD38-positive, IL3r-alpha-positive,
> IL5r-alpha-positive, and CD45RA-negative eosinophil progenitor cell."

**Axiom in `cl-edit.owl`:** the logical definition includes
`has plasma membrane part`
`PR:000001015 receptor-type tyrosine-protein phosphatase C isoform CD45RA`.

**Cited:** PMCID:PMC2626675, which is PMID:19114669, "Identification of the
human eosinophil lineage-committed progenitor: revision of phenotypic
definition of the human common myeloid progenitor" (2009,
[PubMed](https://pubmed.ncbi.nlm.nih.gov/19114669/)). Its abstract says:

> "The IL-5Ralpha(+)CD34(+)CD38(+)IL-3Ralpha(+)CD45RA(-) hEoPs gave rise
> exclusively to pure eosinophil colonies ..."

**Problem:** the cited paper agrees with the definition (CD45RA-negative), so
the axiom is the wrong side. CL's own comment on the term says "Markers are
associated with human cells", which matches the human data in the paper.

**Fix:** change the axiom to `lacks_plasma_membrane_part`
`PR:000001015 receptor-type tyrosine-protein phosphatase C isoform CD45RA`.
**Confidence:** high that the axiom is wrong; high for the fix.
**Related:** none found.

### E6. A Kit-positive progenitor with an axiom that says it lacks Kit

Found 9 Nov 2026.

**Term:** `CL:0002044 Kit-positive, integrin beta7-high basophil mast progenitor cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0002044))

> "A basophil mast progenitor cell that is Beta-7 integrin-high,
> Kit-positive FcRgammaII/III-positive and Sca1-negative."

**Axiom in `cl-edit.owl`:** the logical definition includes
`lacks_plasma_membrane_part`
`PR:000002065 mast/stem cell growth factor receptor` (Kit).

**Problem:** the label and the definition both say Kit-positive; the axiom says
it lacks Kit. CL's comment on the term says "Markers are associated with mouse
cells". The definition cites no paper, so I could not check the original data.

**Fix:** change the axiom to `has plasma membrane part`
`PR:000002065 mast/stem cell growth factor receptor`.
**Confidence:** high that the axiom is wrong (the label and text agree with
each other); medium for the fix, since I did not see the source paper.
**Related:** none found.

## Synonyms that contradict the label

### I9. A CD4-negative term with "CD4-positive" exact synonyms

Found 4 Dec 2026, during the [December mapping audit](../reports/mapping_audit_2026-12.md)
(SOULCAP's CD4-/CD8- gamma/delta T cell is mapped to this term).

**Term:** `CL:0000803 CD4-negative CD8-negative gamma-delta intraepithelial T cell`
([OLS4](https://www.ebi.ac.uk/ols4/ontologies/cl/classes?obo_id=CL:0000803))

**In `cl-edit.owl`:** three exact synonyms:

> "CD4-positive, gamma-delta intraepithelial T lymphocyte"
> "CD4-positive, gamma-delta intraepithelial T-cell"
> "CD4-positive, gamma-delta intraepithelial T-lymphocyte"

**Problem:** the label and the definition ("A gamma-delta intraepithelial T
cell that has the phenotype CD4-negative and CD8-negative.") say CD4-negative;
the exact synonyms say CD4-positive and leave out CD8. An exact synonym must
mean the same as the label, so a search for CD4-positive gamma-delta cells
lands on a CD4-negative term. Its sibling
`CL:0000802 CD8-alpha alpha positive, gamma-delta intraepithelial T cell`
has synonyms of the same pattern that do match its own label ("CD8-positive,
gamma-delta intraepithelial T lymphocyte"), so these look copied and edited
only half-way.

**Fix:** "CD4-positive" to "CD4-negative, CD8-negative" in all three, e.g.
"CD4-negative, CD8-negative, gamma-delta intraepithelial T lymphocyte"; or
remove them.
**Confidence:** high that they are wrong; medium-high for the wording.
**Related:** none found (searched obophenotype/cell-ontology issues and PRs
for the CL ID and the synonym text, 4 Dec 2026). Separately, SOULCAP's
mapping to this term is item M1 for Dr. Diehl.
