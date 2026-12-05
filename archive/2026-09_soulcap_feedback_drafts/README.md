# 2026-09: draft marker fixes and feedback for SOULCAP

**What:** two drafts of the marker-string fixes to send to SOULCAP, kept
unchanged:

| File | What it is |
|---|---|
| [proposed_marker_fixes.xlsx](proposed_marker_fixes.xlsx) | Hand-written corrections for marker strings with spaces or syntax errors (first version July 2026, updated September 2026) |
| [soulcap_feedback.tsv](soulcap_feedback.tsv) | Draft feedback, never sent: (0) general rules such as no spaces inside marker names, (a) rows with syntax errors with a suggested fix, (b) rows with no *Required phenotypic markers*. Built 2026-09-28 from the 2026-09-18 sync and the spreadsheet above |

**Outcome:** superseded by the proposed copy of the `Marker Combinations`
sheet for Kelly, [reports/marker_combinations_proposed.xlsx](../../reports/marker_combinations_proposed.xlsx)
(built by `uv run soulcap-propose-sheet`; items F14 to F18 in
[docs/feedback_from_dr_osumi_sutherland.md](../../docs/feedback_from_dr_osumi_sutherland.md)).
Its "Changes" and "For Kelly" tabs carry the same fixes and questions, and
multi-word marker names now use underscores (`MR1_Tetramer`), as agreed with
SOULCAP (F16), where these drafts ran the words together (`MR1Tetramer`).
Moved here from `reports/` on 4 Dec 2026; nothing reads them.

**Reproduce:** not regenerable; the drafts were hand-reviewed.
