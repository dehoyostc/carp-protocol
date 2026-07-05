# CARP v0.2.5 — Release Summary

## What this release is

CARP v0.2.5 closes out a reconciliation effort that had been overdue for a while: two parallel lines of work on the representation layer — a lightweight patch track (supersession, an adversarial spec review) and the actual shipped 7-object ontology with its working engine and test suite — had drifted into two different things calling themselves "v0.2." This release merges them into one implementation, fixes a validation bug that had been silently broken since the ontology shipped, and adds a real feature (`category_status`) that closes a known gap in how CARP represents silence.

Nothing here is speculative. Every fixture, every schema change, and every engine behavior described below was run and verified before being called done.

---

## What changed

**Supersession became real.** CARP objects could already be marked `superseded` in their lifecycle metadata, but the protocol had no way to say *why* — was it new evidence, a correction, or an authoritative override? All 7 core schemas now carry a `reason` field (`evidence_revision`, `error_correction`, `entity_change`, `authority_override`), plus `authority`, `reason_note`, and `effected_at`. The engine now surfaces this as an audit trail whenever it excludes a superseded object from evaluation.

**Silence became legible.** A Profile could previously only say "assessed" or "unassessed" for a category — which meant "the entity was asked and declined to answer" and "the agent never got around to asking" looked identical. That's a real gap: one is a transparent, respected refusal; the other is an open question. `profile_scope.category_status` now distinguishes four states per category — `disclosed`, `declined`, `not_applicable`, `unknown` — and the engine reports `declined` and `unknown` as distinct, non-conflated signals.

**Schema validation started actually working.** Every schema in the repository referenced definitions (`$defs/timestamp`, cross-file object references) that didn't exist or didn't resolve correctly. In practice, this meant profile validation had to be bypassed entirely to run anything — a correctness gap that had been invisible because nothing was checking. It's fixed now, for real, not worked around.

**The documentation caught up to the code.** The README and architecture overview were still describing an earlier, four-object version of CARP and claiming a Disclosure mechanism existed when it didn't. Both now accurately describe what's implemented and what isn't.

**Dead tooling was removed, not patched around.** A duplicate adversarial test runner with a hardcoded path to a machine that doesn't exist is gone. There is now exactly one runner for each job.

---

## Why it changed

The short version: the project had reached the point where "what does CARP v0.2 actually say" no longer had one answer. Two people (well — two threads of work) had each built a real, defensible v0.2, and neither knew about the other. That's a normal thing to happen mid-project, and the right response isn't to pick a winner and throw the other away — it's to figure out which ideas from each side were genuinely good, and fold them into one thing. That's what this release is.

The validation bug is a separate story: it's the kind of thing that hides until someone actually tries to use the thing being validated for something real, which is exactly what happened here.

---

## What problems this solves

- **Curation by omission.** Before this release, an agent could satisfy every stated rule about honest disclosure while still going silent on an entire category — and a receiving agent had no way to tell "nothing to report" from "not asked." `category_status` closes that gap.
- **The interpretive vs. decisive reconciliation gap.** Prior versions of CARP could express "the agent revised its own view given new evidence" but had no way to express "an authority overrode the agent's inference regardless of what it believed." `authority_override` gives that its own name.
- **False confidence in an untested protocol.** Every profile in the repository was silently failing validation. That's fixed, and it's now something future changes can actually be checked against.

---

## Compatibility impact

**Nothing breaks.** Every change in this release is additive:
- The new schema fields are optional additions to existing objects — no field was removed or renamed.
- `category_status` sits alongside the existing `assessed_categories`/`unassessed_categories` arrays rather than replacing them, and the engine only uses the new field for categories that actually declare it — a Profile using only the old arrays behaves exactly as it did before this release. This was verified directly, not assumed: the existing fixture that exercises the old behavior produces byte-identical output before and after.
- The one behavioral bug fix (schema validation) makes previously-invalid data get correctly flagged as invalid. If anything downstream was relying on validation being silently skipped, that reliance was never actually safe.

---

## New adversarial coverage

The adversarial suite grew from 13 to 15 fixtures:

- **AF-014** — proves an authority-driven override (the entity correcting the agent's own inference) is recorded and surfaced distinctly from an ordinary evidence-based revision.
- **AF-015** — proves `declined` and `unknown` are surfaced as genuinely different signals, that the new field correctly takes precedence over the legacy arrays only where it's actually used, and that closed-out categories (`not_applicable`, fully `disclosed`) generate no false alarms.

All 15 fixtures pass, along with the full schema-validation suite. One pre-existing, unrelated conformance mismatch (a single fixture pair scoring differently than an old expectation file predicted) remains open and is documented — it predates this release and isn't something this work introduced or was scoped to fix.

---

## Remaining deferred work: the Exchange layer

A handful of real findings from the original review turned out not to be Representation-layer problems at all — they're Disclosure-layer problems, and CARP doesn't have a Disclosure layer yet. Specifically: what a bounded, purpose-limited release of a Profile actually looks like; how a confidence threshold should interact with a requirement to disclose known contradictions; what happens when a required disclosure references something outside its original scope; and how a receiving agent is expected to track what it's been given so it can honor expiry and revocation.

These are being held deliberately, not forgotten — building that mechanism now, under this release's pressure, would mean inventing it hastily rather than by design. They're the natural starting requirements list for whatever the Exchange-layer specification becomes.
