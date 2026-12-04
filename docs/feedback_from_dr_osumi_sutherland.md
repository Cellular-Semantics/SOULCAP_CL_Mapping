# Feedback from Dr. Osumi-Sutherland

David's advice on how to improve this repo, each item paired with the action
that answers it and where that action stands. Decisions Dr. Diehl has to make
are tracked separately, in [decisions_for_dr_diehl.md](decisions_for_dr_diehl.md).

Last updated: 4 December 2026. Sources so far: the 19 October 2026 review
meetings (with Dr. Diehl; recorded without speaker labels, so attribution to
David is from context), the 20 October 2026 SOULCAP meeting (Fathom notes
with speaker labels) and the 9 November 2026 meeting with Dr. Diehl (local
Whisper transcript without speaker labels, so attribution is from context).

## How items move

| Status | Means |
|---|---|
| **New** | Feedback recorded; the action is not yet agreed or started |
| **Planned** | Action agreed; not started (or deliberately deferred) |
| **In progress** | Work started; what's left is stated |
| **Done** | Action finished; commits listed |

When David gives new feedback, add it as **New** with the date and a short
paraphrase, and write the proposed action. Move it along as work happens, and
list the commits when it is done.

## Feedback and actions

### Stop agents making things up (19 Oct 2026, his top request)

| # | Feedback | Action | Status |
|---|---|---|---|
| F1 | Keep ontology terms as name-ID pairs in one fixed format, and check them against OAK or a lookup service | `uv run soulcap-check-ids` checks every CL/PR/GO/UBERON/CHEBI/NCBITaxon, UniProt and HGNC ID in curated tables and docs against OLS4, UniProt and HGNC; missing, obsolete or mislabelled IDs fail. A write hook blocks edits that add a bad ID | **Done** (`faea969`). Its one finding, the `CL:0000803` rename, is with Dr. Diehl (M1) |
| F2 | Extract each quote once into a lookup table that agents never edit, and check quotes elsewhere against it | Verified quotes in `literature/evidence.tsv` are frozen by fingerprint; a test fails if one changes. `uv run soulcap-check-quotes` checks PMID-cited doc quotes against them. The 22 doc quotes missing from the table were added and 17 verified | **In progress** (`7361c10`, `c243074`, `b7a8a55`). Left: Dr. Diehl reviews the 5 that can't be verified (Q1 to Q5), then the doc-quote check joins the test suite |

### How the agent work is built

| # | Feedback | Action | Status |
|---|---|---|---|
| F3 | Turn skills into cleanly importable modules with a standard output shape, and tests and evaluations built in (19 Oct) | To define: pick one skill as a pilot and agree the output shape with David | **New** |
| F4 | Don't let Claude bake its knowledge into rigid, overfitted scripts; use the agent's flexibility (19 Oct, repeated 20 Oct) | David reviews the mapping agent himself (his item below); then agree what to change | **New** |
| F5 | Tools should look up a single term instead of downloading everything; example `soulcap-cl-pro` (19 Oct) | Add single-term lookup to the tools that only work in bulk, starting with `soulcap-cl-pro` | **New** |
| F6 | Reports are too complicated; biologists need a boiled-down view (19 Oct) | A plain mapping table (SOULCAP markers, which are in CL, CL markers not in SOULCAP, labels on both sides) was built for the 20 Oct meeting and shared with Kelly. Next: bring its builder into the repo as a command with tests | **In progress**. Coordinate with David's fix for repeated markers in that table |

### Repo tasks

| # | Feedback | Action | Status |
|---|---|---|---|
| F7 | The audit dashboard can't be rebuilt from the repo because its data is on Alex's laptop; its tables need labels on both sides (19 Oct) | Commit the inputs or generate them from public sources; add labels | **New** |
| F8 | Add a normalisation step after `soulcap-sync` that rewrites known bad marker strings into the standard form (19 Oct) | Build it from the proposed fixes. Agreed with SOULCAP on 20 Oct: multi-word marker names use underscores (e.g. MR1_Tetramer). On 28 Nov the grammar in [MARKER_SYNTAX.md](../MARKER_SYNTAX.md) still did not allow `_`. On 9 Nov David said not to wait on Kelly for this (F16) | **In progress**: the rewrite rules are being built for the proposed sheet copy (F14) |
| F9 | One marker-resolution table to sign off: the "Confirm with David" rows and GO complex terms for CD8 and similar (19 Oct) | Merge into one table in [marker_mappings/](../marker_mappings/README.md) and get sign-off. Addressed to Dr. Diehl (confirmed by Alex, 4 Dec 2026); Alex is doing it because Dr. Diehl has no time. 4 Dec 2026: GO-complex half **done**. Alex approved seven token → GO mappings (TCRab, TCRgd, IgD, IgM, IgG, IgA, IgE; not HLA-DR) in [marker_go_complexes.tsv](../marker_mappings/marker_go_complexes.tsv), each backed by verified quotes, and GO matching is on by default: top-5 agreement 16 → 20 of 80, and no TCR or Ig token blocks a fully resolved cell type any more. See the [trial write-up](../archive/2026-12_go_complex_trial/README.md). CD8 and CD3 still open; CD3 is now the only blocker for 35 cell types | **In progress** (CD3, CD8 left) |
| F10 | Don't add about a million lines of generated JSON to `main` through the PR stack (19 Oct) | Agree with David how to land the stack (review as is, squash at the end, or rebuild) | **New** |
| F11 | A clean licence PR: CC BY 4.0 for data and Apache 2.0 for code, copyright "SOULCAP Foundation" (19 Oct) | Separate PR following issue #7. Needs a new branch, so Alex confirms first; the copyright holder is still unconfirmed with SOULCAP | **Planned** (deferred by Alex on 20 Oct) |
| F12 | Read the SOULCAP sheet's version history through the Google Sheets API (20 Oct) | Work with David on OAuth access, once Kelly grants the permissions | **New** |
| F13 | The `source_columns` field in `marker_protein_gene.csv` confuses readers; drop it (20 Oct) | Remove the column and update its readers and tests | **New** |

### Working with SOULCAP's sheet (9 Nov 2026)

Agreed plan for this cycle: Alex G makes a second copy of the sheet with the
IDs, the marker fixes and the obvious CL mappings, and sends it to Kelly with
a deadline; Dr. Diehl reviews the harder CL mappings. We now have write access
to SOULCAP's Google Sheet, but the copy is used so the master isn't changed
before Kelly agrees.

| # | Feedback | Action | Status |
|---|---|---|---|
| F14 | Duplicate the `Marker Combinations` sheet and make the fixes in the copy, marking every changed cell; don't edit the master directly (9 Nov) | `uv run soulcap-propose-sheet` builds [reports/marker_combinations_proposed.xlsx](../reports/marker_combinations_proposed.xlsx) from the latest sync: SOULCAP IDs added, 105 marker cells fixed, changed cells highlighted (28 Nov sync) | **In progress**: built 28 Nov. Left: Alex reviews it, then it goes to Google Drive as a separate spreadsheet |
| F15 | Make Kelly's sign-off easy: a plain table of each error and how it was fixed, with a column where she agrees or not, a few uncertain items flagged for her, no GitHub. Set a deadline, follow up after about a week, and merge the fixes into the master if she hasn't replied by the deadline (9 Nov) | A "Changes" tab (one row per changed cell, with an Agree column) and a "For Kelly" tab in the copy. On 28 Nov it had 3 questions: the bracket guess in the four monocyte rows (also flagged in Changes), markers with no +/- in T helper and CD4 PanT helper, and 30 cell types with no required phenotypic markers. Alex sends it with a deadline and follows up | **In progress**. Deadline and send date to be set by Alex |
| F16 | Spaces in marker names: stop waiting for a decision. Underscores or the existing dash rule both work; pick one, put it in the copy and give Kelly a time limit to object (9 Nov) | Use underscores, as agreed with SOULCAP on 20 Oct (F8): `MR1_Tetramer`, `CD1d-a-GalCer_Tetramer`. TCR V genes as one word, as the sheet already writes `TCRVa24`: `TCRVd1`, `TCRVg9`, `TCRVb11`. `_` added to the grammar (28 Nov) | **In progress**: in the copy; waits on Kelly |
| F17 | Fill in the obvious CL mappings that match by name alone (e.g. neutrophil, eosinophil, B cell) in the copy; the marker-based ones need an immunologist (Dr. Diehl) to review (9 Nov) | Fill the copy's `OLS CL identifier` only where the curated proposal is Exact, not flagged uncertain, and its CL label (or exact synonym) matches the SOULCAP name. On 28 Nov: 16 filled, 6 already in the sheet and agreeing, 58 for Dr. Diehl (listed in the copy's CL mappings tab). Basophil isn't a name match (our proposal is `mature basophil`), so it is with Dr. Diehl | **In progress**: Dr. Diehl's review of the 58 not yet scheduled |
| F18 | Record whether each CL mapping is broad or exact, ignoring species (9 Nov) | `match_type` in `mappings/curated_mappings.tsv` already records it; the copy shows it in a new `CL match type (proposed)` column | **In progress**: in the copy |
| F19 | Use the SOULCAP IDs everywhere in the workflow, never change them, and report when a name–ID pair changes in the sheet, since rows can be inserted or edited (9 Nov) | After the IDs are in the sheet, make `soulcap-sync` read them and report changed name–ID pairs | **New** |
| F20 | Package SOULCAP marker strings, mapped to PRO and to CL terms (with SOULCAP's references), as JSON that can go into a CL release, so others can use official SOULCAP markers (e.g. for the HCA immune atlas). Aim for a plan by the next meeting and a first release by the end of 2026, improving it with each release (9 Nov; optional for this cycle) | Draft a JSON structure | **New** |
| F21 | Write the work up: a short paper, and possibly a conference talk next year (9 Nov; Dr. Diehl agreed) | Later, once the sheet is signed off | **New** |

### Guidance to keep applying

| # | Feedback | How it is applied |
|---|---|---|
| G1 | Species checks only make sense for CL's markers (SOULCAP markers are all human); don't let the gap log become general CL quality checking (19 Oct) | Keep species work tied to mapped CL terms; record only mapping-related gaps |
| G2 | Give biologists simple tables, not many-column reports (19 Oct) | Default to the plain mapping-table format for anything shared with SOULCAP |

## David's own actions (don't duplicate without asking him)

From the 20 October 2026 Fathom notes:

- Send the marker label fixes and syntax doc to Kelly for sign-off, including his older list of requested changes as a Google Doc.
- Set up a nightly GitHub Action that runs the parser on the SOULCAP sheet, with a manual trigger, and sends the report to Kelly.
- Review and improve the mapping agent, and fix the repeated marker entries in the mapping table.

From the 9 November 2026 meeting:

- Reply to Ryan's Slack message about the ISAC 2027 workshop proposal (a line saying we are mapping SOULCAP into CL).
- Moved the next call back a week, past Thanksgiving, to Monday 30 November 2026.
- The PR stack (F10) still hadn't been merged.
