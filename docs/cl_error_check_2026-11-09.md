# Cell Ontology error check, 9 November 2026

For Dr. Diehl. Companion to [immune_cell_error_check_2026-11-09.md](immune_cell_error_check_2026-11-09.md),
which covers the immune cell hierarchy (terms under `CL:0000738 leukocyte`).
This file covers errors in the rest of CL. It continues the numbering of
[cl_error_check_2026-11.md](cl_error_check_2026-11.md) (E1 to E4, with E1, E3
and E4 now archived). Found 9 Nov 2026 with `uv run soulcap-cl-error-check`, a
manual run (not the scheduled Saturday routine).

All checked on 9 Nov 2026 against `cl-edit.owl` on CL `master`, the term
labels and PR terms in OLS4, and each PMID in Europe PMC and NCBI PubMed.
None is the subject of an existing obophenotype/cell-ontology issue or PR
(searched by CL ID and by the PMID or misspelling).

## E5. An eosinophil progenitor defined as CD45RA-negative, with an axiom that says CD45RA-positive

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

## E6. A Kit-positive progenitor with an axiom that says it lacks Kit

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

## E7. An ISBN written as a PMID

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

## E8. A nonexistent PMID on the deuterosomal cell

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
**Related:** none found. Same pattern as B6b and B8: a PMID typed in by hand
with a digit added.

## E9. "hematopoeitic" in five definitions, and "erythropoeisis" in one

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

## Not reported (for the record)

- **Cited paper is the right one:** a sublingual gland demilune acinar cell
  term (created in September 2026, so not yet in the OLS4 release; I did not
  log it) cites PMID:3389305, "Ultrastructural observations on human
  sublingual gland", Am J Anat, 1988. The checker suggested PMID:33893305, a
  2021 kidney paper, so the cited one is correct.
- **Kept for a later run (real, not yet written up):**
  `CL:0004126 retinal ganglion cell C2 outer` ("dendritic dendritic tree") and
  `CL:0002425 early T lineage precursor` (definition says CD127-negative, axiom
  `has plasma membrane part` `PR:000001869 interleukin-7 receptor subunit alpha`).
  This run stopped at five finds. Most of the 123 other (non-immune) genus
  mismatch candidates were not worked through this time.

## Question

For each: file it as a CL issue, or drop it? E5 to E9 need no biology choice
except E7 (which book) and E6 (confirm Kit-positive in the source).
