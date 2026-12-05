# Mapping audit, December 2026

A re-check of all 80 proposed SOULCAP → CL mappings in
[mappings/curated_mappings.tsv](../mappings/curated_mappings.tsv) against CL's
current marker axioms, now that GO complexes (TCRab, TCRgd and the Ig classes)
are matched alongside PRO proteins. Done 4 Dec 2026 for Dr. Diehl and
Dr. Osumi-Sutherland, who will go over the 80 mappings with Alex. Each
proposal now also cites verified literature (see
[Literature support](#literature-support)).

This is the evidence and drift half of Milestone 3, not the whole milestone:
it checks whether the evidence behind each proposal still holds, not what the
SOULCAP curators intended (that needs the Sheet's planned broad/exact and
comment columns). **No mapping decision was changed.** All 80 are still
`needs_review`; a clean entry here is not an approval.

## Inputs

| Input | Before (the proposals' last check) | Now |
|---|---|---|
| CL → PRO marker axioms | Ubergraph, 29 Jun 2026 | Ubergraph, 5 Dec 2026: CL release 2026-06-08, PRO 73.1 ([provenance](cl_pro_relationships.provenance.json)) |
| CL → GO marker axioms | not used | Ubergraph, 4 Dec 2026, GO 2026-07-26 ([provenance](cl_go_relationships.provenance.json)); token map [marker_go_complexes.tsv](../marker_mappings/marker_go_complexes.tsv) |
| SOULCAP Sheet | synced 28 Nov 2026 | re-synced 4 Dec 2026, no change in any tab |

The "before" column below is the committed audit of 4 Dec 2026 (commit
`951a8dc`), which still used the June axioms and no GO.

## What changed since the proposals were checked

- **CL's PRO marker axioms barely moved:** 12 added and 2 removed out of
  4,527. The only one on an immune term SOULCAP covers: `CL:0020002 mucosal-associated invariant T cell, human`
  no longer lacks CD161 (KLRB1) and now has it at a high level. No proposal
  maps to that term.
- **GO matching added support to 28 proposals** (B cell subsets through
  IgD/IgM/IgG/IgA/IgE, T cell rows through TCRab/TCRgd). **No proposal lost
  support and none is contradicted** by any CL axiom.
- **One proposed CL term was redefined:** `CL:0000803 CD4-negative CD8-negative gamma-delta intraepithelial T cell`
  (finding A).
- Marker evidence now: 61 partial support, 13 no marker support, 6 invalid
  profiles (was 54, 20 and 6).

## Findings

Letters match the Flag column of the table at the end.

### A. CD4-/CD8- TCRgd (SC000073) → `CL:0000803 CD4-negative CD8-negative gamma-delta intraepithelial T cell`

**Proposed as:** Exact; partial support (3 markers).

**Finding:** CL renamed this term after the proposal was made, and its
definition (OLS4, 4 Dec 2026) is now "A gamma-delta intraepithelial T cell
that has the phenotype CD4-negative and CD8-negative." SOULCAP's row is a blood
cell, so Exact claims a tissue the SOULCAP type doesn't have. Already item M1
in [decisions_for_dr_diehl.md](../docs/decisions_for_dr_diehl.md).

**Suggested action:** re-curate, for example Broad to
`CL:0000798 gamma-delta T cell`. OLS4 has no blood double-negative γδ term.

### B. Five CD56+ gamma-delta T cell rows (SC000054 to SC000058) → `CL:4052055 mature NK T cell, human`

**Proposed as:** Broad; partial support (1 marker each).

**Finding:** `CL:4052055 mature NK T cell, human` is a subclass of
`CL:0000814 mature NK T cell`, defined (OLS4) as "A mature alpha-beta T cell of
a distinct lineage ...". A gamma-delta T cell cannot be under it, so Broad
(CL term wider than the SOULCAP type) doesn't hold. With TCRgd now matched,
the matcher ranks real gamma-delta terms above the proposal for these rows.
Repo issue #13 proposes renaming the term to "CD56-positive T cell, human"; if
CL accepts that, and drops the alpha-beta parent, the mapping would fit.

**Suggested action:** for Dr. Diehl: map these rows Broad to
`CL:0000798 gamma-delta T cell` until a CD56-positive T cell term exists, or
keep them waiting on issue #13.

### C. Three mixed CD56+ T cell rows (SC000046 to SC000048) → `CL:4052055 mature NK T cell, human`

**Proposed as:** Broad; partial support (1 marker each).

**Finding:** same as B, but weaker: these rows (CD56+ T cell, CD56+ CD4 T
cell, CD56+ CD8 T cell) don't split by TCR type, so they include gamma-delta
cells that the alpha-beta CL term excludes. The five TCRab rows (SC000049 to
SC000053) are consistent with the term.

**Suggested action:** decide together with B and issue #13.

### D. Six proposals can't be checked: invalid marker strings in the Sheet

Classical, non-classical, intermediate and all monocytes (SC000017 to
SC000020: unexpected ")"), iNKT (SC000059) and MAIT (SC000074: "|" and spaces
mixed in one group). The fixes are in the proposed sheet copy for Kelly
([marker_combinations_proposed.xlsx](marker_combinations_proposed.xlsx), F14).

**Suggested action:** re-audit these six once Kelly accepts the fixes.

### E. Eleven Exact proposals rest on the name alone

B cell (SC000023), antibody secreting cell (SC000024), T cell (SC000045),
and eight naive, central memory, effector memory and TEMRA T cell rows
(SC000082 to SC000103) show no marker support. The first three map to CL terms
with no marker axioms. The eight T cell subsets have no Required phenotypic
markers in the Sheet at all (they are defined only by their parent gate), so
there is nothing to compare. This was already so in July; it is not a new
problem, but these Exact claims can't be confirmed from markers.

**Suggested action:** none for CL. The empty Required columns are one of the
questions in the "For Kelly" tab (F15). Literature support (below) is the
main evidence for these rows.

### F. Five proposals map to CL terms with a marker contradicted in the literature

NK2, CTNK, NK1, NK3 (SC000002 to SC000005) map to the CD56-bright and CD56-dim
NK terms, whose "lacks HLA-DRA" assertion human data contradicts (filed as
CL#3795, item B1). Plasmablast (SC000025) maps to `CL:0000980 plasmablast`,
whose CD138 assertion is contradicted (superseded by Dr. Diehl's own
restructure, item D1). See [pro_marker_species_support.tsv](pro_marker_species_support.tsv).

**Suggested action:** none; the mappings don't depend on those markers, and
the CL side is already tracked.

### G. Eight proposals flagged uncertain in July: still uncertain

ILCp (SC000006) and seven T cell rows with unusual CD4/CD8 or TCR
combinations (SC000064, SC000065, SC000068 to SC000072). Their notes say CL
has no matching term. An OLS4 search on 4 Dec 2026 (CD8-positive and
CD4-positive gamma-delta, double-negative and double-positive alpha-beta, and
CD4-positive CD8-positive T cell) found only thymocyte and intraepithelial
terms, so the notes still hold.

**Suggested action:** keep as they are; candidates for new CL terms if
SOULCAP wants them.

### H. Mature B (SC000029) → `CL:0000785 mature B cell` looks narrower than its CL term

**Proposed as:** Exact; partial support (2 markers).

**Finding (from the literature pass):** SOULCAP's Mature B gate is CD27-
CD38lo/-, so it holds naive, T3 and double-negative cells but not CD27+ memory
B cells. CL's mature B cell is wider: CL defines `CL:0000787 memory B cell` as
"a mature B cell that is long-lived ...", and Sanz et al. 2019 describe the
human mature compartment as "containing naïve B cells; germinal center (GC) B
cells; memory B cells; and antibody-secreting cells (ASC)" (EV00355). The CL
term is broader than the SOULCAP type, so Exact claims too much.

**Suggested action:** for Dr. Diehl: change to Broad.

### I. Two Broad proposals point the wrong way (SC000062, SC000063)

**Proposed as:** Broad, CD4+ T cell → `CL:0000624 CD4-positive, alpha-beta T cell`
and CD8+ T cell → `CL:0000625 CD8-positive, alpha-beta T cell`.

**Finding:** in this repo Broad means the CL term is broader
([mappings/README.md](../mappings/README.md)). These SOULCAP rows are
TCR-agnostic (alpha-beta and gamma-delta), while the CL terms are alpha-beta
only, so the CL term is the narrower one. The literature agrees that the
difference is small but real: almost all CD4+ and CD8+ T cells are TCRαβ+
(Wu et al. 2022, EV00396 and EV00397), and CD4+ and CD8+ gamma-delta T cells exist (Hu et
al. 2023). The double-positive row (SC000064, Broad to
`CL:0000789 alpha-beta T cell`) is fine in practice: peripheral CD4+ CD8+ T
cells are almost exclusively TCRαβ+ (Quandt et al. 2014).

**Suggested action:** for Dr. Diehl: change SC000062 and SC000063 to Narrow.

### J. CD4+ TCRab Temra (SC000103) has a more exact CL term

**Proposed as:** Exact to
`CL:4030002 effector memory CD45RA-positive, alpha-beta T cell, terminally differentiated`.

**Finding:** that term is not CD4-specific ("An alpha-beta memory T cell with
the phenotype CD45RA-positive."). CL also has
`CL:0001087 effector memory CD4-positive, alpha-beta T cell, terminally differentiated`,
defined as "A CD4-positive, alpha beta memory T cell with the phenotype
CD45RA-positive, CD45RO-negative, and CCR7-negative", which is SOULCAP's
CD4+ Temra. The proposal's note says no such term was found; it exists in
the current CL release (checked in OLS4, not obsolete).

**Suggested action:** re-curate: Exact to `CL:0001087 effector memory CD4-positive, alpha-beta T cell, terminally differentiated`.

### K. T3 (SC000030): the gate may not separate T3 from naive B cells

**Proposed as:** Exact to `CL:0000960 T3 B cell`.

**Finding:** Sanz et al. 2019 note that T3 B cells cannot be resolved
without MitoTracker Green (EV00354). SOULCAP's T3 gate (CD27- CD38lo/-|CD10lo,
CD24+ IgD+) does not use it.

**Suggested action:** none for the mapping; a question for SOULCAP (via
Kelly) on how T3 is meant to be gated.

## Literature support

Every one of the 80 proposals now cites verified literature in the
`literature_evidence` column of
[curated_mappings.tsv](../mappings/curated_mappings.tsv) (evidence IDs,
`|`-separated). 138 new quotes (EV00315 to EV00452, plus three existing rows
on switched-class memory B cells) were cut programmatically from the Europe
PMC open-access full text, matched word for word by `soulcap-evidence verify`
(all 138 `verified = yes`) and frozen in
[evidence_quote_lock.tsv](../literature/evidence_quote_lock.tsv). Paper
metadata (PMID, DOI, first author, publication type) comes from Europe PMC.
113 quotes support a proposal and 25 qualify one.

| Source | PMID | Quotes |
|---|---|---:|
| Cossarizza et al. 2021, flow cytometry guidelines (3rd edition) | PMID:34910301 | 61 |
| Sanz et al. 2019, human B cell and plasma cell classification | PMID:31681331 | 15 |
| Gherardin et al. 2018, human blood MAIT cell subsets | PMID:29437263 | 14 |
| Van Acker et al. 2017, CD56 in the immune system | PMID:28791027 | 13 |
| Wu et al. 2022, double-negative T cells | PMID:35222392 | 11 |
| Sosa-Hernández et al. 2020, B cell subsets in COVID-19 | PMID:33343585 | 7 |
| Hu et al. 2023, gamma-delta T cells | PMID:37989744 | 6 |
| Kaneko et al. 2020, Bcl-6 Tfh cells in COVID-19 | PMID:32877699 | 4 |
| Metcalfe et al. 2016, mast cell, basophil and eosinophil biomarkers | PMID:26904159 | 2 |
| Stewart et al. 2021, peripheral B cell subsets (single cell) | PMID:33815362 | 2 |
| Quandt et al. 2014, peripheral CD4CD8 double-positive T cells | PMID:24667579 | 2 |
| Gustafson et al. 2015, human myeloid immunophenotypes | PMID:25799053 | 1 |

The new rows are candidates for a curator to confirm: each names its SOULCAP
cell type in `candidate_subject_ids` and leaves `subject_id` blank, as
[literature/README.md](../literature/README.md) asks. The `notes` column says
which mapping the quote supports and what it shows. `soulcap-audit` now fails
a mapping that cites a missing or unverified evidence ID
(`literature_evidence_unverified`) and warns when every cited quote only
qualifies it (`literature_only_qualifies`). Six proposals have only
qualifying literature: Mature B (finding H) and the five CD56+ gamma-delta
rows (finding B).

The literature pass also found one more CL error, I10 in
[cl_errors_for_decision.md](../docs/cl_errors_for_decision.md):
`CL:0000971 IgM memory B cell` is defined as an unswitched memory B cell,
which CL defines as IgD-positive.

## All 80 proposals

Rank is where the matcher (PRO + GO, explicit marker policy) places the
proposed term for that row's markers; "not indexed" means the CL term has no
marker axioms. A low rank alone is not a finding: many proposals are
name-based by design (their `note` says so). Literature counts the verified
quotes the proposal cites in `literature_evidence`.

| SOULCAP | Abbreviation | Proposed CL term | Match | Marker evidence, before → now (matched markers) | Matcher rank | Literature (quotes) | Flag |
|---|---|---|---|---|---:|---|---|
| SC000001 | NK | `CL:0000623 natural killer cell` | Exact | partial support (3) | 6 | 2 |  |
| SC000002 | NK2 | `CL:0000938 CD16-negative, CD56-bright natural killer cell, human` | Exact | partial support (5) | 1 | 2 | F |
| SC000003 | CTNK | `CL:0000939 CD16-positive, CD56-dim natural killer cell, human` | Exact | partial support (5) | 3 | 2 | F |
| SC000004 | NK1 | `CL:0000939 CD16-positive, CD56-dim natural killer cell, human` | Broad | partial support (5) | 3 | 2 | F |
| SC000005 | NK3 | `CL:0000939 CD16-positive, CD56-dim natural killer cell, human` | Broad | partial support (5) | 3 | 2 | F |
| SC000006 | ILCp | `CL:0001074 CD34-positive, CD56-positive, CD117-positive common innate lymphoid precursor, human` | Broad | partial support (3) | 3 | 1 | G |
| SC000007 | ILC | `CL:0001065 innate lymphoid cell` | Exact | partial support (3) | 162 | 1 |  |
| SC000008 | ILC1 | `CL:0001067 group 1 innate lymphoid cell` | Exact | partial support (3) | 171 | 1 |  |
| SC000009 | ILC2 | `CL:0001081 group 2 innate lymphoid cell, human` | Exact | partial support (5) | 25 | 1 |  |
| SC000010 | ILC3 | `CL:0001078 group 3 innate lymphoid cell, human` | Exact | partial support (4) | 118 | 1 |  |
| SC000011 | cDC | `CL:0000990 conventional dendritic cell` | Exact | partial support (4) | 20 | 1 |  |
| SC000012 | cDC1 | `CL:0002394 CD141-positive myeloid dendritic cell` | Exact | partial support (7) | 2 | 1 |  |
| SC000013 | cDC2 | `CL:0002399 CD1c-positive myeloid dendritic cell` | Exact | partial support (7) | 2 | 1 |  |
| SC000014 | pDC | `CL:0001058 plasmacytoid dendritic cell, human` | Exact | partial support (4) | 36 | 1 |  |
| SC000015 | Basophil (PBMC) | `CL:0000043 mature basophil` | Exact | partial support (5) | 2 | 3 |  |
| SC000016 | Basophil (WB) | `CL:0000043 mature basophil` | Exact | partial support (5) | 1 | 2 |  |
| SC000017 | Mono | `CL:0000576 monocyte` | Exact | invalid profile | — | 1 | D |
| SC000018 | CMo | `CL:0000860 classical monocyte` | Exact | invalid profile | — | 1 | D |
| SC000019 | NCMo | `CL:0000875 non-classical monocyte` | Exact | invalid profile | — | 1 | D |
| SC000020 | IntMo | `CL:0002393 intermediate monocyte` | Exact | invalid profile | — | 1 | D |
| SC000021 | Neutrophil | `CL:0000775 neutrophil` | Exact | partial support (4) | 10 | 1 |  |
| SC000022 | Eosinophil | `CL:0000771 eosinophil` | Exact | partial support (5) | 4 | 1 |  |
| SC000023 | B cell | `CL:0000236 B cell` | Exact | no marker support | not indexed | 1 | E |
| SC000024 | ASC | `CL:0000946 antibody secreting cell` | Exact | no marker support | not indexed | 2 | E |
| SC000025 | PB | `CL:0000980 plasmablast` | Exact | partial support (6) | 3 | 1 | F |
| SC000026 | PC | `CL:0000786 plasma cell` | Exact | partial support (2) | 6 | 2 |  |
| SC000028 | T1/T2 B | `CL:0000818 transitional stage B cell` | Broad | partial support (5) | 1 | 2 |  |
| SC000029 | Mature B | `CL:0000785 mature B cell` | Exact | partial support (2) | 48 | 1, 1 qualifying | H |
| SC000030 | T3 | `CL:0000960 T3 B cell` | Exact | partial support (4) → partial support (5) | 9 | 2, 1 qualifying | K |
| SC000031 | Naive | `CL:0000788 naive B cell` | Exact | partial support (4) → partial support (5) | 5 | 2 |  |
| SC000032 | BDN | `CL:0000981 double negative memory B cell` | Exact | partial support (4) → partial support (5) | 1 | 2 |  |
| SC000033 | BDN1 | `CL:0000981 double negative memory B cell` | Broad | partial support (4) → partial support (5) | 2 | 4 |  |
| SC000034 | BDN2 | `CL:0000981 double negative memory B cell` | Broad | partial support (4) → partial support (5) | 1 | 4 |  |
| SC000035 | BDN3 | `CL:0000981 double negative memory B cell` | Broad | partial support (4) → partial support (5) | 2 | 3 |  |
| SC000036 | BDN4 | `CL:0000981 double negative memory B cell` | Broad | partial support (4) → partial support (5) | 2 | 3 |  |
| SC000037 | Bmem | `CL:0000787 memory B cell` | Exact | partial support (3) | 39 | 1 |  |
| SC000039 | Unswitched | `CL:0000970 unswitched memory B cell` | Exact | partial support (4) → partial support (6) | 7 | 1 |  |
| SC000040 | IgM only | `CL:0000971 IgM memory B cell` | Exact | partial support (3) → partial support (5) | 2 | 1 |  |
| SC000041 | Switched | `CL:0000972 class switched memory B cell` | Exact | partial support (4) → partial support (5) | 13 | 3 |  |
| SC000042 | IgA | `CL:0000973 IgA memory B cell` | Exact | partial support (4) → partial support (7) | 8 | 3 |  |
| SC000043 | IgG | `CL:0000979 IgG memory B cell` | Exact | partial support (4) → partial support (6) | 4 | 3 |  |
| SC000044 | IgE | `CL:0000948 IgE memory B cell` | Exact | partial support (4) → partial support (7) | 8 | 3 |  |
| SC000045 | T cell | `CL:0000084 T cell` | Exact | no marker support | not indexed | 2 | E |
| SC000046 | CD56+ T cell | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) | 87 | 3, 2 qualifying | C |
| SC000047 | CD56+ CD4 T cell | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) | 132 | 3, 2 qualifying | C |
| SC000048 | CD56+ CD8 T cell | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) | 121 | 3, 2 qualifying | C |
| SC000049 | CD56+ TCRab | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) → partial support (2) | 44 | 3, 1 qualifying |  |
| SC000050 | CD56+ CD4+ TCRab | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) → partial support (2) | 77 | 3, 1 qualifying |  |
| SC000051 | CD56+ CD8+ TCRab | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) → partial support (2) | 73 | 3, 1 qualifying |  |
| SC000052 | CD56+ CD4+/CD8+ TCRab | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) → partial support (2) | 83 | 3, 1 qualifying |  |
| SC000053 | CD56+ CD4-/CD8- TCRab | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) → partial support (2) | 41 | 3, 1 qualifying |  |
| SC000054 | CD56+ TCRgd | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) | 94 | 2, 2 qualifying | B |
| SC000055 | CD56+ CD4+ TCRgd | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) | 126 | 2, 2 qualifying | B |
| SC000056 | CD56+ CD8+ TCRgd | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) | 137 | 2, 2 qualifying | B |
| SC000057 | CD56+ CD4+/CD8+ TCRgd | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) | 132 | 2, 2 qualifying | B |
| SC000058 | CD56+ CD8-/CD8- TCRgd | `CL:4052055 mature NK T cell, human` | Broad | partial support (1) | 106 | 2, 2 qualifying | B |
| SC000059 | iNKT | `CL:0000814 mature NK T cell` | Exact | invalid profile | — | 1 | D |
| SC000060 | TCRab | `CL:0000789 alpha-beta T cell` | Exact | no marker support → partial support (1) | 289 | 1 |  |
| SC000061 | TCRgd | `CL:0000798 gamma-delta T cell` | Exact | no marker support → partial support (1) | 217 | 1 |  |
| SC000062 | CD4+ T cell | `CL:0000624 CD4-positive, alpha-beta T cell` | Broad | partial support (2) | 70 | 2, 1 qualifying | I |
| SC000063 | CD8+ T cell | `CL:0000625 CD8-positive, alpha-beta T cell` | Broad | partial support (2) | 60 | 2, 1 qualifying | I |
| SC000064 | CD4+/CD8+ T cell | `CL:0000789 alpha-beta T cell` | Broad | no marker support | 312 | 1 | G |
| SC000065 | CD4-/CD8- T cell | `CL:0000084 T cell` | Broad | no marker support | not indexed | 2 | G |
| SC000066 | CD4+ TCRab T cell | `CL:0000624 CD4-positive, alpha-beta T cell` | Exact | partial support (2) → partial support (3) | 16 | 2 |  |
| SC000067 | CD8+ TCRab T cell | `CL:0000625 CD8-positive, alpha-beta T cell` | Exact | partial support (2) → partial support (3) | 11 | 1 |  |
| SC000068 | CD4+/CD8+ TCRab T cell | `CL:0000789 alpha-beta T cell` | Broad | no marker support → partial support (1) | 204 | 1 | G |
| SC000069 | CD4-/CD8- TCRab T cell | `CL:0000789 alpha-beta T cell` | Broad | no marker support → partial support (1) | 223 | 1 | G |
| SC000070 | CD4+ TCRgd T cell | `CL:0000798 gamma-delta T cell` | Broad | no marker support → partial support (1) | 184 | 1 | G |
| SC000071 | CD8+ TCRgd T cell | `CL:0000798 gamma-delta T cell` | Broad | no marker support → partial support (1) | 255 | 1 | G |
| SC000072 | CD4+/CD8+ TCRgd | `CL:0000798 gamma-delta T cell` | Broad | no marker support → partial support (1) | 190 | 1 | G |
| SC000073 | CD4-/CD8- TCRgd | `CL:0000803 CD4-negative CD8-negative gamma-delta intraepithelial T cell` | Exact | partial support (2) → partial support (3) | 56 | 2 | A |
| SC000074 | MAIT | `CL:0000940 mucosal-associated invariant T cell` | Exact | invalid profile | — | 2 | D |
| SC000082 | CD4+ TCRab Tcm | `CL:0000904 central memory CD4-positive, alpha-beta T cell` | Exact | no marker support | 246 | 1 | E |
| SC000085 | CD8+ TCRab Tcm | `CL:0000907 central memory CD8-positive, alpha-beta T cell` | Exact | no marker support | 247 | 1 | E |
| SC000087 | Tnaive | `CL:0000898 naive T cell` | Exact | no marker support | 249 | 1 | E |
| SC000089 | CD4+ TCRab Tnaive | `CL:0000895 naive thymus-derived CD4-positive, alpha-beta T cell` | Exact | no marker support | 246 | 1 | E |
| SC000092 | CD8+ TCRab Tnaive | `CL:0000900 naive thymus-derived CD8-positive, alpha-beta T cell` | Exact | no marker support | 250 | 2 | E |
| SC000096 | CD4+ TCRab Tem | `CL:0000905 effector memory CD4-positive, alpha-beta T cell` | Exact | no marker support | 246 | 1 | E |
| SC000099 | CD8+ TCRab Tem | `CL:0000913 effector memory CD8-positive, alpha-beta T cell` | Exact | no marker support | 247 | 1 | E |
| SC000103 | CD4+ TCRab Temra | `CL:4030002 effector memory CD45RA-positive, alpha-beta T cell, terminally differentiated` | Exact | no marker support | 248 | 1 | J E |
