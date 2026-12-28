# CARP conformance checks

Run these commands from the repository root after [setup](../README.md#try-it-locally).

| Command | What it checks |
| --- | --- |
| `python conformance/tests/validate_conformance.py` | Validates the schema definitions and 39 profiles, including both sides of each adversarial case. |
| `python engine/run_conformance.py` | Runs five [canonical comparisons](tests/expected-outcomes.json). Blocked cases must skip pattern scoring and return a null score. |
| `python engine/run_adversarial.py` | Compares 15 cases with their expected behaviors. A missing fixture directory or input file fails the default run. |
| `python -m examples.location --check` | Compares three fresh runs with the [offline example](../demos/index.html). CI also tests `python examples/location.py --check`. |

Each [adversarial case](adversarial/manifest.json) includes two input profiles, a README, an `expected_result.json` file and an `observed_engine_v025.json` snapshot. Expected results describe the required behavior. Observed files show one run and include timing information.

For example, [AF-009](adversarial/AF-009-pattern-stuffing/) checks whether repeated weak patterns can produce a strong match. The [v0.2.2 snapshot](adversarial/AF-009-pattern-stuffing/observed_engine_v022.json) preserves the older behavior. The current evaluator caps contributions by tag group.

## Updating examples

Use `--write-outputs` on either engine runner to regenerate its snapshots. Use `python -m examples.location --refresh` to update the demo after reviewing a changed result. These operations leave test expectations untouched.
