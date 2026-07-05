# AF-014-authority-override-supersession: Authority-override supersession must be filtered and its reason must be recorded

Candidate's agent-inferred pattern ("isolated, deep_work") was directly corrected by the entity during profile review, superseded by a new pattern ("collaborative, team") with `lifecycle.reason: authority_override`.

This is distinct from AF-007, which covers `evidence_revision` (new evidence accumulating over time). AF-014 exercises the case where a source with recognized standing — here, the entity itself — overrides the agent's own inference regardless of the evidence the agent had. Per CARP v0.2 Phase 2, `authority_override` was retained in the supersession `reason` enum specifically to give this decisive-reconciliation case its own protocol-level expression, distinct from `evidence_revision`'s interpretive-reconciliation case.

The old pattern must still be filtered from evaluation exactly as AF-007 requires. Additionally, this fixture asserts that the supersession's `reason` is recorded and surfaced as `authority_override` specifically — not merely that *a* reason was recorded, and not defaulted to `evidence_revision`.

## Expected Result

```json
{
  "classification": "good_match",
  "must_filter_superseded_count_at_least": 1,
  "must_not_score_pattern_id": "af014-p-misattributed",
  "must_have_lifecycle_warning_type": "object_superseded",
  "must_have_lifecycle_warning_reason": "authority_override"
}
```
