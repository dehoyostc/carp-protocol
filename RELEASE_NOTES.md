# Release Notes

## v0.2.4-alpha (current)

**Status:** Alpha. Not production-ready. Interfaces and object definitions may change.

**Summary:** This release reconciles two previously divergent development threads into one canonical CARP v0.2 implementation, fixes a systemic schema-validation defect that had silently affected every profile in the repository, and brings all documentation, tooling, and generated artifacts into agreement with the actual shipped ontology and engine.

### Schema improvements

- All 7 core object schemas (`evidence`, `observation`, `pattern`, `claim`, `constraint`, `divergence`, `profile`) gained a Supersession-aware `lifecycle` block: `superseded_by`, `reason` (`evidence_revision` | `error_correction` | `entity_change` | `authority_override`), `reason_note`, `authority`, `effected_at`. Additive only — no existing field removed or renamed.
- Fixed a systemic defect where every schema referenced `$defs/timestamp` and `$defs/nullableTimestamp` that were never defined anywhere in the repository. Added the missing `$defs` block to the 7 schemas that needed it.
- Fixed `profile.schema.json`'s 7 cross-file `$ref`s (e.g. `"agent-relationship.schema.json"`), which did not match the target schemas' actual `$id` filenames (`.../agent-relationship-v0.2.schema.json`) and could therefore never resolve, regardless of how validation was invoked.

### Supersession support (new)

- `LifecycleGuard` now surfaces *why* and *by whom* a superseded object was excluded, as an `object_superseded` audit warning (reason, authority, reason_note, effected_at, successor id). Exclusion logic itself is unchanged from prior behavior — verified identical `filter_summary` and surviving-object output against the existing `AF-007` fixture before and after.
- `AF-007-superseded-stale-pattern` enriched with a real `evidence_revision` example.
- New fixture `AF-014-authority-override-supersession` exercises the `authority_override` case specifically (a source with standing overriding the agent's own inference), distinct from AF-007's `evidence_revision` case.

### Validation fixes

- `ProfileLoader` rewritten to build a proper `referencing.Registry` covering the full schema set, replacing a bare `jsonschema.validate()` call that had no way to resolve cross-file `$ref`s. **Schema validation now works for real** — previously, every profile in this repository failed validation with `Unresolvable: agent-relationship.schema.json`, meaning validation had to be bypassed entirely to run anything. All 37 fixture profiles in the repository now validate correctly.
- `conformance/tests/validate_conformance.py` had the same defect independently (its own un-registried validator, plus a wrong schema path resolving to a nonexistent `conformance/schemas/` directory) and is now fixed the same way.
- Bumped `requirements.txt` to `jsonschema>=4.18.0` (the version that introduced the `referencing`-based `Registry` API this fix depends on).

### Runner fixes

- `engine/run_conformance.py` and `engine/run_adversarial.py` both had stale default paths/imports from an incomplete prior refactor (`engine_v02_3.py`, `carp_v022_conformance_suite/`, `carp_v023_adversarial_fixtures/` — none of which exist). Fixed to point at the actual repository layout.
- `run_conformance.py --write-outputs` additionally had a bug writing to `engine/examples/conformance_outputs/` instead of the real, tracked `examples/conformance_outputs/` — fixed, and the stray directory it had produced was removed.
- `run_adversarial.py` gained a `must_have_lifecycle_warning_reason` assertion (needed to verify AF-014's point specifically) and its `--write-outputs` filename was aligned to the established `observed_engine_v0XX.json` convention.
- **Deleted** `conformance/adversarial/run_adversarial_suite.py` — a duplicate runner with a non-existent absolute path (`/mnt/data/engine_v02_3.py`) and several assertion checks silently missing relative to `run_adversarial.py`. One canonical adversarial runner now exists.

### Documentation reconciliation

- `README.md` and `docs/architecture-overview.md` previously described CARP as a Claim/Profile/Divergence/Disclosure-only protocol (the v0.1 model) and stated Disclosure was a defined, working mechanism. Both now correctly describe the actual 7-object ontology and correctly state that Disclosure is deferred to a future Exchange-layer spec — this was a substantive contradiction with `specs/CARP-v0.2.md`, not a wording issue.
- `specs/CARP-v0.2.md` fully regenerated from the actual schemas/engine (it had been an unrevised copy of v0.1 content under a renamed filename) and reconciled on licensing: it previously stated licensing was `[TBD]`, contradicting the repository's own checked-in MIT `LICENSE` file and `README.md`'s explicit CC BY 4.0 (spec) / MIT (implementation) statement. Now consistent with both.
- Fixed dead links in `docs/architecture-overview.md` (`../specs/CARP-v0.1.md`, `../principles/CARP-design-principles.md` — neither path exists) and a stale "CARP v0.1" version attribution in `docs/why-now.md`'s footer and two `demos/*.html` files.
- Flagged `docs/CARP-v0.3-knowledge-layers.md` with an explicit status note: it describes concepts ("Belief Graph," "Reconciliation Engine," "CARP Projection," "CARP Axioms") absent from the actual v0.2 implementation and disconnected from everything else in this repository. Its ultimate disposition (historical / future roadmap / draft) needs a decision from the repository owner — not resolved in this release.
- AF-count references updated from "AF-001 through AF-013" to "...through AF-014" everywhere they appeared (`README.md`, `conformance/README.md`).

### Repository cleanup

- Removed the duplicate adversarial runner (see above).
- Regenerated all generated artifacts against the current engine: `examples/conformance_outputs/*.json` (5 files) and `conformance/adversarial/AF-*/observed_engine_v024.json` (14 files, renamed from `observed_engine_v023.json` to match the freshly-regenerated content's version label).
- Corrected the engine's self-reported metadata: `"engine": "engine_v02_3.py"` was a factual error (no such file exists in this repository) — now correctly reports `"engine.py"`.

### Known issues carried forward

- `marcus.profile.json ↔ vantage.profile.json` fails the canonical conformance suite (expects `bad_match`, engine produces `constraint_blocked`). Confirmed via `git stash` against the pre-reconciliation original that this is pre-existing and unrelated to any work in this release.
- L2 (Authentication) and L3 (Trust & Authorization) layers are not yet defined. See `docs/architecture-overview.md`.
- `docs/CARP-v0.3-knowledge-layers.md`'s status is unresolved (see Documentation reconciliation, above).

## v0.2.3-alpha

**Status:** Alpha. Not production-ready. Interfaces and object definitions may change.

### What's in this release

- CARP v0.2 specification (`specs/CARP-v0.2.md`)
- Exchange engine v0.2.3 with full conformance suite runner
- 9 JSON schemas covering all core CARP objects
- 13 adversarial fixtures (AF-001 through AF-013)
- 5 conformance example outputs across named fixture pairs
- Profile recovery report demo (`demos/profile-recovery-report.html`)

### Engine changes in v0.2.3

- Added `MAX_POSITIVE_TAG_GROUP_DELTA` capping to prevent duplicate low-evidence pattern stuffing from inflating compatibility scores (resolves AF-009)
- Orphaned divergence reference detection (AF-011)
- Relationship depth spoofing resistance (AF-012)
- Clock manipulation and selective expiry detection (AF-013)
- Confidence now reflects pattern evidence quality and stability, not raw score

### Known issues

- AF-009 pattern-stuffing check: the capping logic is active and producing correct results in v0.2.3 (`ambiguous_match`). Prior v0.2.2 results in `observed_engine_v022_results.json` show the unfixed behavior for reference.
- Conformance suite schemas are v0.2.2; will be updated to v0.2.3 schemas in the next release.
- `NEGATION_TAGS` semantic opposition table is engine-local and should be promoted to a documented ontology before independent conformance claims.
- L2 (Authentication) and L3 (Trust & Authorization) layers are not yet defined. See `docs/architecture-overview.md`.

## v0.2.2-alpha

- Initial conformance suite with fixtures for Jordan/Vessel, Priya/Fieldstone, Sam/Arclight, Marcus/Vantage, River/Arclight
- Pattern comparison engine with tag-group scoring
- Constraint evaluation layer

## v0.1

- Initial CARP specification draft
- Basic claim, profile, divergence, and disclosure primitives
- CARP simulation demonstrating agent-to-agent exchange
