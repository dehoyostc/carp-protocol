# AF-015 · Declined compensation and unknown location

The candidate explicitly declined to share compensation. The agent has no location information. The candidate also marked work environment inapplicable and four other categories disclosed. The two older scope arrays are empty.

The evaluator must return exactly these two critical scope warnings for the candidate.

| Category | Reason |
| --- | --- |
| `compensation` | `declared_declined` |
| `location` | `declared_unknown` |

The organization uses the older arrays. It contributes no gaps. Swapping the two reasons or adding a warning for a closed category must fail this test. See [the expected output checks](expected_result.json) and [the scope rules](../../../specs/CARP-v0.2.md#53-profile-scope-and-silence).
