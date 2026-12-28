# CARP architecture

The [v0.2 specification](../specs/CARP-v0.2.md) covers representation. The [Python evaluator](../engine/engine.py) demonstrates how an application might use two existing profiles. Running it locally requires no agent network, model provider or negotiation service.

## What the evaluator does

1. Read two profiles and validate them when a schema directory is supplied.
2. Exclude expired, revoked, archived and superseded objects. Retain warnings about affected records.
3. Check constraints. A hard conflict stops pattern scoring. A missing fact can leave a requirement unresolved.
4. Compare the remaining patterns when permitted by the constraint check. Claims supply context for explanations. Divergences can generate questions.
5. Return JSON with a classification, a score when available, warnings and traces to the input objects.

[Marcus and Vantage](../examples/conformance_outputs/marcus__vantage.json) show a hard stop. [Jordan and Vessel](../examples/conformance_outputs/jordan__vessel.json) show a scored comparison with tensions.

## Boundaries

| Layer | Responsibility | Status |
| --- | --- | --- |
| L7 · Application | Decide how to use a profile in a particular domain | Outside the specification |
| L6 · Negotiation | Compare proposals and negotiate permitted terms between agents | Proposed |
| L5 · Exchange | Request and release selected information for a defined purpose, with expiry and revocation | Proposed |
| **L4 · Representation** | **Describe evidence, observations, patterns, claims, constraints, divergences and profiles** | **Draft specification, schemas and reference evaluator** |
| L3 · Trust and authorization | Establish consent and the limits of delegated authority | Proposed |
| L2 · Authentication | Verify agent identity and its relationship to the represented party | Proposed |
| L1 · Transport | Carry messages | Left to the host system |

The caller is responsible for deciding what data may be supplied. A privacy label, declared authorization or suggested expiry in a profile does not enforce access control. The [exchange example](../demos/carp-exchange-visualizer.html) uses a fictional script to illustrate proposed behavior.

## Negotiation policy · Planned

**Status** — Planned for a future layer. CARP v0.2 implements no negotiation or acceptance mechanism.

> An agent may commit to terms only within limits its person has set in advance. Accepting the final agreement stays with the person.

[Design principles](CARP-design-principles.md) · [Object model](CARP-v0.2-ontology.md) · [Rationale](CARP-v0.2-rationale.md) · [Open questions](CARP-v0.2-open-questions.md)
