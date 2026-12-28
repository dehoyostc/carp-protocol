# CARP v0.2.5-alpha

A candidate declined to share compensation. The agent also has no information about location. A receiving system can now distinguish these two cases and avoid treating a refusal as an invitation to ask again.

## What changed

The optional `profile_scope.category_status` field supports four values. In [AF-015](../../conformance/adversarial/AF-015-declined-vs-unknown-category-status/), the reference evaluator reports these outcomes.

| Category | Status | Warning reason |
| --- | --- | --- |
| Compensation | `declined` | `declared_declined` |
| Location | `unknown` | `declared_unknown` |
| Work environment | `not_applicable` | None |
| Work style | `disclosed` | None |

The evaluator distinguishes the reasons in its output and currently makes the same confidence adjustment for each warning. This field describes the information available. It cannot prove that a profile is complete or that disclosure was authorized.

## Upgrading

Existing v0.2 profiles can keep their scope arrays. Add explicit statuses one category at a time. For any category without an explicit status, the evaluator uses the older arrays. The wire version remains `carp-0.2`.

The [specification](../../specs/CARP-v0.2.md#53-profile-scope-and-silence) gives a JSON example. The [test instructions](../../conformance/README.md) cover validation and reproducible comparisons.
