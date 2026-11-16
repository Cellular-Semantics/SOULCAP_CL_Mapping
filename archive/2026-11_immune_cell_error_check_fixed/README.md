# 2026-11: immune cell error check, fixed items

**What:** the errors from [docs/immune_cell_error_check_2026-11.md](../../docs/immune_cell_error_check_2026-11.md)
that the Cell Ontology has fixed: I1 (`CL:0002475`), I2 (`CL:0000818`) and
the `CL:0002507` half of I3.

**Outcome:** Dr. Diehl reviewed them in the 9 Nov 2026 meeting and chose a
definition rewording for each. Alex Grover filed them as one issue,
[obophenotype/cell-ontology#3861](https://github.com/obophenotype/cell-ontology/issues/3861).
CL's bot opened [PR #3864](https://github.com/obophenotype/cell-ontology/pull/3864)
with the three definition changes, merged 12 Nov 2026. No hierarchy changes.

**Not here:** `CL:0002508` (the other half of I3) was left out of the issue
and still has the old wording, so the live document stays in `docs/`.

**Reproduce:** the errors were found with `uv run soulcap-cl-error-check
--immune-only`; the three fixed terms no longer appear once CL's next release
is out. The ledger ([reports/cl_error_check_ledger.tsv](../../reports/cl_error_check_ledger.tsv))
records them as `reported`.

| File | What it is |
|---|---|
| [immune_cell_error_check_2026-11_fixed.md](immune_cell_error_check_2026-11_fixed.md) | The original I1, I2 and I3 write-ups, unchanged, with their fix status |
