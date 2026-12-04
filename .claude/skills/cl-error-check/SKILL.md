---
name: cl-error-check
description: Find verified errors in Cell Ontology terms (wrong or nonexistent definition PMIDs, typos, wording slips, definitions that disagree with CL's own axioms or hierarchy) and add them to one of two live lists for Dr. Diehl, docs/cl_errors_simple.md (easy fixes) or docs/cl_errors_for_decision.md (his call needed). Moves fixed or dropped items to archive/cl_errors_fixed.md. Run on demand, not on a schedule; invoke when asked to look for CL errors, bad PMIDs, definition typos or immune cell hierarchy errors, or to tidy the error lists.
---

You find real errors in the Cell Ontology and add them to two live lists so
Dr. Diehl can decide whether to file them. **Simple errors come first**: Alex
asked (4 Dec 2026) for the checker to find small human errors such as wrong
PMIDs and typos, which can be fixed without a biology decision. Within each
kind, Dr. Diehl asked (3 Nov 2026) for a focus on the **immune cell
hierarchy** (terms under `CL:0000738 leukocyte`). Never pad: zero new finds is
an acceptable result. You never file anything with CL: filing goes through
the `cl-upstream-issue-filing` skill after Dr. Diehl says "file".

This runs **on demand** (when Alex asks). The scheduled cloud routine was
stopped on 4 Dec 2026, and the dated per-run files
(`docs/cl_error_check_<date>.md`, `docs/immune_cell_error_check_<date>.md`)
were replaced by the lists below; don't create new dated files.

Read [CLAUDE.md](../../../CLAUDE.md) first (identifier rules, branch rules,
before-committing checks) and the two lists to match their format.

## Files

| File | Role |
|---|---|
| `uv run soulcap-cl-error-check` | Downloads `cl-edit.owl` from CL `master`, checks every live definition, writes ranked candidates to `data/cl_error_candidates.tsv` (gitignored). Kinds: `malformed_pmid`, `missing_pmid`, `near_miss_pmid`, `typo`, `marker_conflict` (a marker stated one way and asserted another), `genus_mismatch` (definition opens "A <CL term>" that isn't an asserted ancestor). Column `immune_hierarchy` is `yes` for terms under `CL:0000738 leukocyte`; `--immune-only` keeps just those. |
| [docs/cl_errors_simple.md](../../../docs/cl_errors_simple.md) | Open errors with an easy fix and no biology choice: wrong or nonexistent PMIDs, ISBNs or DOIs written as PMIDs, typos and doubled words, wording slips where the label and logic already agree, a marker axiom that contradicts a label and definition that agree (or that the cited paper settles). One summary table at the top, then one section per item, grouped by kind. |
| [docs/cl_errors_for_decision.md](../../../docs/cl_errors_for_decision.md) | Open errors where Dr. Diehl must choose the fix: which of two conflicting statements is wrong, add a parent or reword, a possible species difference, a modelling question. Same layout, grouped immune first, then the rest. |
| [archive/cl_errors_fixed.md](../../../archive/cl_errors_fixed.md) | Items that CL has fixed or Dr. Diehl dropped, moved unchanged with a **Status** line on top, in two sections: "Simple fixes" and "Decisions". |
| [reports/cl_error_check_ledger.tsv](../../../reports/cl_error_check_ledger.tsv) | Every candidate already decided: `reported` (with the list it is in as `report`) or `rejected` (checked, not an error). The CLI skips these. Add a row for **every** candidate you check. The file uses CRLF line endings; keep them. |
| Numbering | Permanent and never reused: I for immune terms, E for the rest, across both lists, the archive and the ledger's `note` column. A new find takes the next free number in its series. |
| [docs/decisions_for_dr_diehl.md](../../../docs/decisions_for_dr_diehl.md) | One item in section 1 (New) per batch of new finds, naming the numbers and linking the lists. |

## Steps

1. `uv sync --extra dev`, then `uv run soulcap-cl-error-check`. If NCBI is
   unreachable, rerun with `--offline` and say so.
2. Take candidates **simple kinds first** (`malformed_pmid`, `missing_pmid`,
   `near_miss_pmid`, `typo`), then `marker_conflict`, then `genus_mismatch`;
   immune terms first within each kind. Verify each as below. Stop when Alex's
   requested number is reached (default: 10 new finds) or the candidates run
   out. Group identical typos across terms into one find.
   - The term exists, isn't obsolete, and has that exact label in OLS4
     (`https://www.ebi.ac.uk/api/ols4/v2/ontologies/cl/classes?obo_id=CL:...`,
     or the `ols4` MCP / `ontology-term-lookup` skill). A term on CL `master`
     but not yet in the OLS4 release would fail `soulcap-check-ids`: skip it
     and don't log it, so it comes back after the next release.
   - The error is still in `data/cl-edit.owl` (master), quoted exactly.
   - **PMIDs:** look up the cited PMID **and** the suggested one in PubMed
     (NCBI esummary or the PubMed connector) and Europe PMC
     (`uv run soulcap-europepmc`). A `near_miss_pmid` is only an error if the
     cited paper clearly doesn't fit the term and the suggested one does. Both
     members of a pair are listed; usually one is fine, so reject it. A
     number that isn't a PMID may be an ISBN (check the ISBN-10/13 checksum)
     or a PMCID.
   - **Typos:** a real misspelling or doubled word, not a legitimate
     construction (e.g. "CD8-alpha alpha" is the CD8aa homodimer), and not a
     British spelling or a gene symbol.
   - **genus_mismatch:** the CLI follows asserted parents only. Fetch the
     term's `hierarchicalAncestors` from OLS4; if the genus is among them,
     reject it. Otherwise check the logical definition and relations in
     `cl-edit.owl` and say which fix is plausible.
   - **marker_conflict:** find the axiom in `cl-edit.owl` and quote it; look
     up the PR term in OLS4 and confirm it is the protein the text names.
     Reject it if the text is about another cell or both senses can hold.
     Check whether a species difference explains it (see
     `docs/curation_principles.md`).
   - No existing issue or PR already covers it: search
     `https://api.github.com/search/issues?q=repo:obophenotype/cell-ontology+<PMID or CL ID>`
     (or `gh search issues`), and grep this repo's `docs/`, `archive/` and
     `reports/`.
3. **Sort each find into a list.** Simple list if the fix is clear without a
   biology choice (one side is plainly a slip, or the cited source settles
   it). Decision list if Dr. Diehl must pick between fixes or the
   confidence for the fix is low. When unsure, use the decision list.
4. **Write each find** as a new section in its list (and a row in that
   list's summary table): term as `` `CL:nnnnnnn exact label` `` with an OLS4
   link, "Found <date>.", the text quoted from `cl-edit.owl`, what is cited
   (PMID, title, journal, year, PubMed link), what was probably meant and
   why, the fix, and a confidence for "it's wrong" and for the fix
   separately. Never write an ID you didn't just look up.
5. **Move done items to the archive.** For each item in both lists, check it
   against `data/cl-edit.owl` and the decisions doc. An item is done when the
   error is gone from `cl-edit.owl` (quote what it says now) or the decisions
   doc records that Dr. Diehl dropped it. Cut its section (and summary row)
   from the list, paste it unchanged under the matching section of
   `archive/cl_errors_fixed.md` with a **Status** line on top (fixed by which
   CL issue/PR and when, or dropped and why), and update its ledger rows'
   `report` to `archive/cl_errors_fixed.md`.
6. **Ledger:** one row per checked candidate (`reported` with the list path,
   or `rejected` with a one-line reason), `found_on` = today, the E or I
   number at the start of `note`.
7. **Decisions doc:** add one item to section 1 (New) naming the new
   numbers and linking the lists, matching the B10 item's style; note
   archived items in their existing entries. Respect the Next meeting cap
   (at most three CL fixes and three immune hierarchy fixes).
8. **Checks:** `uv run soulcap-check-ids`, `uv run soulcap-check-quotes`,
   `uv run pytest`, `uv run ruff check .`, `uv run ruff format --check .`.
   Fix anything you caused; note pre-existing failures in the summary.
9. **Commit and push only when Alex asks**, on `Alzion_G_717` only (never
   create or switch branches, never touch the `pr-*` branches), following
   the [soulcap-git-workflow](../soulcap-git-workflow/SKILL.md) skill. Commit
   message: `docs: CL errors, <date> (<numbers added or archived>)`.

## Output

End with a short summary: candidates checked, new finds (number, list, term,
one line each), what was rejected and why, items moved to the archive, and
anything that failed (network, checks).
