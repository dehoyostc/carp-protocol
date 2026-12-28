# Release notes

## v0.2.5-alpha

The July 5, 2026 summary was posted without the v0.2.5 code. This release adds that implementation.

This alpha adds an optional way to distinguish information a person declined to share from information an agent lacks. The [release summary](docs/releases/CARP-v0.2.5-Release-Summary.md) includes an example and migration guidance.

- Profiles can set `category_status` for individual categories. Unlisted categories continue to use the older arrays.
- [AF-015](conformance/adversarial/AF-015-declined-vs-unknown-category-status/) checks exactly which category produced each warning.
- The Marcus/Vantage expectation now follows the hard environment rule in AF-002. A block requires the matching constraint and skips scoring. The evaluator’s matching logic is unchanged by this correction.
- A requested schema check now fails if its schema or validator is unavailable. The test workflow checks all 39 profiles, five canonical pairs, 15 adversarial cases and the [location example](examples/location.py).

The scoring rules are provisional. Confidence has no cross-agent calibration. Authentication, permission enforcement, exchange and negotiation remain outside this release.

## v0.2.4-alpha

- Added supersession reasons, authority and successor references to the core schemas. The evaluator reports why a superseded object was excluded when that information is available.
- Resolved timestamp definitions and cross-file schema references. Added AF-014 to cover authority overrides.

## v0.2.3-alpha

- Capped repeated pattern contributions by tag group. AF-009 now catches inflated results from duplicate inputs.
- Separated confidence in the evaluation from the compatibility score.

## v0.2.2-alpha

- Introduced the five canonical comparisons, constraint evaluation and pattern scoring.

## v0.1

- Explored a claim-centered representation and a simulated exchange.
