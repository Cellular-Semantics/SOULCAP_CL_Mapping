# SOULCAP mapping audit

Generated: not recorded (deterministic rebuild)
Mapping evidence resolution: legacy

[Open dashboard](audit_dashboard.html) · [Audit data](audit_data.json)

- registered entities: 127
- source rows: 127
- mapping records: 80
- source entities with proposals: 80
- source entities without proposals: 47
- unresolved source rows: 0
- uncertain proposals: 8
- invalid marker cells: 26
- invalid profile rows: 23
- evidence statuses: {"partial_support": 61, "invalid_profile": 6, "no_marker_support": 13}
- review statuses: {"needs_review": 80}
- marker statuses: {"mapped": 55, "no_gene_mapping": 3, "documented_nonprotein_or_reagent": 3, "documented_complex_or_family": 10, "source_artifact_needs_review": 4}
- gap records: 29
- species human statuses: {"supported": 33, "not_assessed": 70, "contradicted": 3, "no_evidence_found": 11, "not_applicable": 27}
- species mouse statuses: {"no_evidence_found": 12, "not_assessed": 61, "not_applicable": 47, "contradicted": 3, "supported": 21}
- finding severities: {"error": 23, "warning": 14, "info": 81}

## Provenance

```json
{
  "export_inputs": "match",
  "differences": [],
  "upstream_checked": false,
  "agreement": "historical_without_ids",
  "ontology_snapshot_date": "2026-06-29",
  "ontology_age_days": null,
  "export_decisions": "match",
  "export_evidence": "match"
}
```

## Review queue

- error / invalid_profile / SOULCAP:SC000017: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000018: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000019: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000020: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000059: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000074: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000075: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000076: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000077: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000078: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000079: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000107: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000109: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000110: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000111: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000112: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000113: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000114: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000123: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000124: 2 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000125: 1 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000126: 2 marker cell(s) cannot be scored.
- error / invalid_profile / SOULCAP:SC000127: 2 marker cell(s) cannot be scored.
- warning / species_marker_contradicted / CL:0000937 / PR:000001381: Mouse evidence contradicts the CL marker assertion; see reports/pro_marker_species_support.tsv.
- warning / species_marker_contradicted / CL:0000938 / PR:000002015: Human evidence contradicts the CL marker assertion; see reports/pro_marker_species_support.tsv.
- warning / species_marker_contradicted / CL:0000939 / PR:000002015: Human evidence contradicts the CL marker assertion; see reports/pro_marker_species_support.tsv.
- warning / species_marker_contradicted / CL:0000980 / PR:000001935: Human evidence contradicts the CL marker assertion; see reports/pro_marker_species_support.tsv.
- warning / species_marker_contradicted / CL:0000980 / PR:000001935: Mouse evidence contradicts the CL marker assertion; see reports/pro_marker_species_support.tsv.
- warning / species_marker_contradicted / CL:0002345 / PR:000001008: Mouse evidence contradicts the CL marker assertion; see reports/pro_marker_species_support.tsv.
- warning / uncertain_proposal / SOULCAP:SC000006: Proposal for CL:0001074 is explicitly uncertain.
- warning / uncertain_proposal / SOULCAP:SC000064: Proposal for CL:0000789 is explicitly uncertain.
- warning / uncertain_proposal / SOULCAP:SC000065: Proposal for CL:0000084 is explicitly uncertain.
- warning / uncertain_proposal / SOULCAP:SC000068: Proposal for CL:0000789 is explicitly uncertain.
- warning / uncertain_proposal / SOULCAP:SC000069: Proposal for CL:0000789 is explicitly uncertain.
- warning / uncertain_proposal / SOULCAP:SC000070: Proposal for CL:0000798 is explicitly uncertain.
- warning / uncertain_proposal / SOULCAP:SC000071: Proposal for CL:0000798 is explicitly uncertain.
- warning / uncertain_proposal / SOULCAP:SC000072: Proposal for CL:0000798 is explicitly uncertain.
- info / evidence_not_recorded / SOULCAP:SC000001: CL:0000623: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000002: CL:0000938: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000003: CL:0000939: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000004: CL:0000939: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000005: CL:0000939: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000006: CL:0001074: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000007: CL:0001065: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000008: CL:0001067: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000009: CL:0001081: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000010: CL:0001078: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000011: CL:0000990: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000012: CL:0002394: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000013: CL:0002399: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000014: CL:0001058: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000015: CL:0000043: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000016: CL:0000043: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000017: CL:0000576: structured fields empty: literature_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000018: CL:0000860: structured fields empty: literature_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000019: CL:0000875: structured fields empty: literature_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000020: CL:0002393: structured fields empty: literature_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000021: CL:0000775: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000022: CL:0000771: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000023: CL:0000236: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000024: CL:0000946: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000025: CL:0000980: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000026: CL:0000786: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000028: CL:0000818: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000029: CL:0000785: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000030: CL:0000960: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000031: CL:0000788: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000032: CL:0000981: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000033: CL:0000981: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000034: CL:0000981: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000035: CL:0000981: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000036: CL:0000981: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000037: CL:0000787: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000039: CL:0000970: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000040: CL:0000971: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000041: CL:0000972: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000042: CL:0000973: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000043: CL:0000979: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000044: CL:0000948: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000045: CL:0000084: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000046: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000047: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000048: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000049: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000050: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000051: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000052: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000053: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000054: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000055: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000056: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000057: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000058: CL:4052055: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000059: CL:0000814: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000060: CL:0000789: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000061: CL:0000798: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000062: CL:0000624: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000063: CL:0000625: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000064: CL:0000789: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000065: CL:0000084: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000066: CL:0000624: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000067: CL:0000625: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000068: CL:0000789: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000069: CL:0000789: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000070: CL:0000798: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000071: CL:0000798: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000072: CL:0000798: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000073: CL:0000803: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000074: CL:0000940: structured fields empty: lexical_evidence, literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000082: CL:0000904: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000085: CL:0000907: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000087: CL:0000898: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000089: CL:0000895: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000092: CL:0000900: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000096: CL:0000905: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000099: CL:0000913: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / evidence_not_recorded / SOULCAP:SC000103: CL:4030002: structured fields empty: literature_evidence, curator_evidence. Legacy narrative may contain evidence.
- info / historical_agreement / Agreement report: Not joined to current rows: this cached report has no verified input provenance.

## Interpretation

- All mappings remain proposals; marker compatibility does not establish equivalence.
- Marker usage is extracted only from valid cells. Invalid cells can hide additional marker usage.
- Empty structured evidence fields do not mean that literature does not exist; consult the narrative.
- CL reverse view covers proposed targets, not the entire Cell Ontology.
- No upstream services were queried. Snapshot age is not proof that an ontology is outdated.
- Species statuses: 'contradicted' means evidence against the CL assertion; 'no_evidence_found' means searched, nothing found (not a contradiction); 'not_applicable' means the species question doesn't apply (term or protein limited to the other species, or a human-only marker on the mouse side); 'not_assessed' means not checked yet.
