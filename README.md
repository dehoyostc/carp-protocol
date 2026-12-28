# CARP · Confidence-Aware Representation Protocol

[![CARP checks](https://github.com/dehoyostc/carp-protocol/actions/workflows/conformance.yml/badge.svg?branch=main)](https://github.com/dehoyostc/carp-protocol/actions/workflows/conformance.yml)
**Draft specification v0.2** · **Python evaluator v0.2.5-alpha**

CARP is a format for AI agents to describe people and organizations. It keeps a claim connected to its source, the evidence supporting it and any evidence that conflicts with it.

**Would you tell someone a job is remote because the team works asynchronously?** A person who needs remote work has a hard requirement. A team’s communication style alone leaves that requirement unresolved.

**[Try the interactive demo](https://dehoyostc.github.io/carp-protocol/)** · [See a proposed exchange](https://dehoyostc.github.io/carp-protocol/carp-exchange-visualizer.html)

[![CARP example showing why an asynchronous team still needs to confirm remote eligibility](https://dehoyostc.github.io/carp-protocol/location.png)](https://dehoyostc.github.io/carp-protocol/)

## Change one fact

These three evaluations use the same synthetic candidate, employer and work patterns. Only the employer’s location policy changes.

| Employer’s policy | Location check | Fit score | Evaluator result |
| --- | --- | ---: | --- |
| Unspecified | Unknown | 0.675 | `ambiguous_match` |
| Fully remote | Pass | 0.675 | `good_match` |
| On-site required | Block | Skipped | `constraint_blocked` |

The first two scores are identical. Confirmation changes what the evaluator can conclude. A direct conflict stops scoring altogether. The score is a heuristic. It has no established relationship to the probability of success.

[Inspect the Python example](examples/location.py) · [Read the specification](specs/CARP-v0.2.md) · [Explore related work](docs/why-now.md)

## Try it locally

From the root of a checkout, using Python 3.12 on macOS or Linux, run the following commands. No API key or model download is needed.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m examples.location
```

You can also run `python examples/location.py` directly.

For a visual walkthrough, open [demos/index.html](demos/index.html) from the checkout in a browser. It shows the same three results using sample data with invented people and organizations. The [exchange mock-up](demos/carp-exchange-visualizer.html) illustrates a possible future interaction using fictional data.

## Inspect the evidence

| Question | What to look for |
| --- | --- |
| [What if someone contradicts their own work history?](conformance/adversarial/AF-006-contradictory-profile/observed_engine_v025.json) | The evaluator preserves the conflict and generates a follow-up question. Self-description adds no points. |
| [Can a repeated pattern inflate the score?](conformance/adversarial/AF-009-pattern-stuffing/) | The evaluator caps contributions from repeated groups of tags. |
| [What happens when a person corrects an inference?](conformance/adversarial/AF-014-authority-override-supersession/observed_engine_v025.json) | The old pattern drops out of scoring. The record keeps the reason and the successor’s ID. |
| [Did the person decline to share, or does the agent lack information?](conformance/adversarial/AF-015-declined-vs-unknown-category-status/observed_engine_v025.json) | The two cases have different warning codes. The current confidence calculation gives both the same weight. |

## Run the checks

```sh
python conformance/tests/validate_conformance.py
python engine/run_conformance.py
python engine/run_adversarial.py
python -m examples.location --check
```

The [suite](conformance/README.md) covers 39 synthetic profiles, five canonical comparisons and 15 adversarial cases. The last command checks the demo against fresh evaluator output.

## How this was built

T.C. de Hoyos led the product design, defined the behavior to test and made the final design decisions. Claude and ChatGPT drafted substantial portions of the implementation, fixtures and documentation, and reviewed each other’s work.

One review caught a disagreement between a test and a rule. [Marcus](conformance/fixtures/marcus.profile.json) requires collaboration. [Vantage](conformance/fixtures/vantage.profile.json) describes isolated work. An older test expected a low match. The [hard-constraint case](conformance/adversarial/AF-002-hard-environment-requirement/) showed why the evaluator should stop earlier. The test now checks which requirement blocked the comparison and confirms that the evaluator skipped scoring.

## Scope and limits

- The [schemas](schemas/) describe evidence, observations, patterns, claims, constraints, divergences and profiles. The [reference evaluator](engine/engine.py) compares two supplied profiles using deterministic rules. It runs without an LLM.
- The evaluator assumes the caller has permission to use the data. It cannot verify sources, enforce disclosure permissions or negotiate agreements. The [architecture](docs/architecture-overview.md) separates those proposed capabilities from the implementation.
- These examples test rule behavior. They establish neither predictive accuracy nor fairness in hiring. Use synthetic data for exploration.

[Design principles](docs/CARP-design-principles.md) · [Design rationale](docs/CARP-v0.2-rationale.md) · [Release notes](RELEASE_NOTES.md)

## License

The specification text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The code is licensed under the [MIT License](LICENSE).
