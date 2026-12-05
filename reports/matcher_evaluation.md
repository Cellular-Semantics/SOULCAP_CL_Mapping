# Matcher evaluation

Target retrieval only; provisional agreement is not validated accuracy.
All cohort cases remain in denominators, including invalid profiles and absent targets.
Primary ranks retain production tie ordering and disqualified candidates. Bounds show tie sensitivity.

## Metrics

```json
{
  "reviewed": {
    "cases": 0,
    "mrr": null,
    "statuses": {},
    "cases_with_missing_targets": 0,
    "top1_disqualified": 0,
    "hit_at_1": null,
    "hit_at_1_optimistic": null,
    "hit_at_1_pessimistic": null,
    "hit_at_3": null,
    "hit_at_3_optimistic": null,
    "hit_at_3_pessimistic": null,
    "hit_at_5": null,
    "hit_at_5_optimistic": null,
    "hit_at_5_pessimistic": null
  },
  "provisional": {
    "cases": 80,
    "mrr": 0.15614433860903318,
    "statuses": {
      "below_top_5": 50,
      "hit_at_5": 20,
      "invalid_profile": 6,
      "target_not_in_index": 4
    },
    "cases_with_missing_targets": 5,
    "top1_disqualified": 0,
    "hit_at_1": 0.0625,
    "hit_at_1_optimistic": 0.1,
    "hit_at_1_pessimistic": 0.0,
    "hit_at_3": 0.2125,
    "hit_at_3_optimistic": 0.225,
    "hit_at_3_pessimistic": 0.075,
    "hit_at_5": 0.25,
    "hit_at_5_optimistic": 0.2625,
    "hit_at_5_pessimistic": 0.175
  }
}
```

## Relation breakdown

```json
{
  "reviewed/Exact": {
    "cases": 0,
    "mrr": null,
    "statuses": {},
    "cases_with_missing_targets": 0,
    "top1_disqualified": 0,
    "hit_at_1": null,
    "hit_at_1_optimistic": null,
    "hit_at_1_pessimistic": null,
    "hit_at_3": null,
    "hit_at_3_optimistic": null,
    "hit_at_3_pessimistic": null,
    "hit_at_5": null,
    "hit_at_5_optimistic": null,
    "hit_at_5_pessimistic": null
  },
  "reviewed/Broad": {
    "cases": 0,
    "mrr": null,
    "statuses": {},
    "cases_with_missing_targets": 0,
    "top1_disqualified": 0,
    "hit_at_1": null,
    "hit_at_1_optimistic": null,
    "hit_at_1_pessimistic": null,
    "hit_at_3": null,
    "hit_at_3_optimistic": null,
    "hit_at_3_pessimistic": null,
    "hit_at_5": null,
    "hit_at_5_optimistic": null,
    "hit_at_5_pessimistic": null
  },
  "reviewed/Narrow": {
    "cases": 0,
    "mrr": null,
    "statuses": {},
    "cases_with_missing_targets": 0,
    "top1_disqualified": 0,
    "hit_at_1": null,
    "hit_at_1_optimistic": null,
    "hit_at_1_pessimistic": null,
    "hit_at_3": null,
    "hit_at_3_optimistic": null,
    "hit_at_3_pessimistic": null,
    "hit_at_5": null,
    "hit_at_5_optimistic": null,
    "hit_at_5_pessimistic": null
  },
  "reviewed/Related": {
    "cases": 0,
    "mrr": null,
    "statuses": {},
    "cases_with_missing_targets": 0,
    "top1_disqualified": 0,
    "hit_at_1": null,
    "hit_at_1_optimistic": null,
    "hit_at_1_pessimistic": null,
    "hit_at_3": null,
    "hit_at_3_optimistic": null,
    "hit_at_3_pessimistic": null,
    "hit_at_5": null,
    "hit_at_5_optimistic": null,
    "hit_at_5_pessimistic": null
  },
  "provisional/Exact": {
    "cases": 50,
    "mrr": 0.15554628366422862,
    "statuses": {
      "below_top_5": 29,
      "hit_at_5": 12,
      "invalid_profile": 6,
      "target_not_in_index": 3
    },
    "cases_with_missing_targets": 4,
    "top1_disqualified": 0,
    "hit_at_1": 0.06,
    "hit_at_1_optimistic": 0.12,
    "hit_at_1_pessimistic": 0.0,
    "hit_at_3": 0.18,
    "hit_at_3_optimistic": 0.2,
    "hit_at_3_pessimistic": 0.08,
    "hit_at_5": 0.24,
    "hit_at_5_optimistic": 0.24,
    "hit_at_5_pessimistic": 0.14
  },
  "provisional/Broad": {
    "cases": 30,
    "mrr": 0.15714109685037414,
    "statuses": {
      "hit_at_5": 8,
      "below_top_5": 21,
      "target_not_in_index": 1
    },
    "cases_with_missing_targets": 1,
    "top1_disqualified": 0,
    "hit_at_1": 0.06666666666666667,
    "hit_at_1_optimistic": 0.06666666666666667,
    "hit_at_1_pessimistic": 0.0,
    "hit_at_3": 0.26666666666666666,
    "hit_at_3_optimistic": 0.26666666666666666,
    "hit_at_3_pessimistic": 0.06666666666666667,
    "hit_at_5": 0.26666666666666666,
    "hit_at_5_optimistic": 0.3,
    "hit_at_5_pessimistic": 0.23333333333333334
  },
  "provisional/Narrow": {
    "cases": 0,
    "mrr": null,
    "statuses": {},
    "cases_with_missing_targets": 0,
    "top1_disqualified": 0,
    "hit_at_1": null,
    "hit_at_1_optimistic": null,
    "hit_at_1_pessimistic": null,
    "hit_at_3": null,
    "hit_at_3_optimistic": null,
    "hit_at_3_pessimistic": null,
    "hit_at_5": null,
    "hit_at_5_optimistic": null,
    "hit_at_5_pessimistic": null
  },
  "provisional/Related": {
    "cases": 0,
    "mrr": null,
    "statuses": {},
    "cases_with_missing_targets": 0,
    "top1_disqualified": 0,
    "hit_at_1": null,
    "hit_at_1_optimistic": null,
    "hit_at_1_pessimistic": null,
    "hit_at_3": null,
    "hit_at_3_optimistic": null,
    "hit_at_3_pessimistic": null,
    "hit_at_5": null,
    "hit_at_5_optimistic": null,
    "hit_at_5_pessimistic": null
  }
}
```

See matcher_evaluation.tsv for per-case failures and matcher_evaluation.json for full evidence and provenance.
