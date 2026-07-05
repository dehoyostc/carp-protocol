# CARP — Confidence-Aware Representation Protocol

**CARP** is an open protocol for structured, privacy-preserving communication between AI agents acting on behalf of people and organizations. It defines how agents describe entities through confidence-weighted, provenance-labeled claims — and how those representations are exchanged safely across agent systems built by different organizations.

---

## The problem

AI agents can now reason, search, plan, and act. What they cannot do — safely, consistently, across systems — is represent the humans and organizations they serve to each other.

Today, when two AI agents need to exchange information about a person or organization, there is no shared format, no authorization layer, no principled way to say: *here is what I know, here is how confident I am, here is what I am permitted to share, and here is where the evidence contradicts itself.*

The result is unstructured disclosure, incompatible representations, and no privacy guarantees.

CARP is an attempt to define the infrastructure layer that makes honest, structured, privacy-preserving agent-to-agent communication possible.

---

## What this repository contains

| Directory | Contents |
|---|---|
| `specs/` | CARP v0.2 specification |
| `docs/` | Architecture overview, design principles, rationale, ontology |
| `schemas/` | JSON schemas for all CARP v0.2 objects |
| `engine/` | Reference implementation (Python, v0.2.4-alpha) |
| `conformance/` | Conformance suite, fixtures, and 14 adversarial tests |
| `examples/` | Example exchange outputs across named fixture pairs |
| `demos/` | Interactive HTML demos of agent exchange and profile recovery |

## Roadmap

| Status | Item |
|---|---|
| ✓ | CARP representation specification (v0.2) |
| ✓ | JSON schemas for all core objects |
| ✓ | Reference implementation (Python) |
| ✓ | Conformance suite with named fixture pairs |
| ✓ | Adversarial test suite (AF-001 through AF-014) |
| Next | Discovery layer (DISCOVER operation) |
| Next | Trust & authorization layer (L3) |
| Next | Negotiation protocol (L6 — MATCH, COMPARE, NEGOTIATE) |
| Next | Multi-agent interoperability across independent implementations |

---

## Core concepts

CARP v0.2 separates representation into seven first-class objects rather than one overloaded primitive (v0.1 built everything from a single Claim — see `docs/CARP-v0.2-rationale.md` for why that changed):

**Evidence** — a source artifact or record that may ground other objects (a document, an observation, an attestation).

**Observation** — a discrete, timestamped data point about an entity.

**Pattern** — a generalization across observations: a recurring, predictive relationship between an entity, an environment, and an outcome.

**Claim** — a communicable assertion about an entity. Not a fact. An assertion with explicit uncertainty (confidence split into evidential weight and stability — see `docs/CARP-v0.2-ontology.md`).

**Constraint** — a boundary condition determining whether an exchange remains viable at all, evaluated before any Claim or Pattern is scored.

**Divergence** — a first-class object representing a meaningful conflict between two representational objects. Not an error. Signal.

**Profile** — a scoped, agent-generated representation of an entity, containing the objects above plus the agent's declared relationship to that entity.

The protocol is designed around **epistemic transparency rather than certainty**.

**Not yet defined in this version:** Disclosure — the controlled, purpose-bound, time-limited release of a Profile to another agent — is deliberately deferred to a future Exchange-layer specification. See `specs/CARP-v0.2.md` §7 for the full list of what's intentionally out of scope for v0.2.

---

## Quick start

Run the reference implementation and verify that all conformance and adversarial tests pass.

```bash
pip install -r requirements.txt
python engine/run_conformance.py
python engine/run_adversarial.py
```

---

## Architecture

CARP is a layered stack. The full layer definitions:

```
L7  Application (hiring, matching, investing — built on CARP, not part of it)
L6  Negotiation (MATCH, COMPARE, NEGOTIATE — planned)
L5  Exchange    (DISCLOSE, VERIFY — not yet defined, planned)
L4  Representation ◄── CARP (this repo)
L3  Trust & Authorization (planned)
L2  Authentication (planned — likely DIDs + VCs)
L1  Transport (delegated to HTTPS, MCP, etc.)
```

See `docs/architecture-overview.md` for the full layer definitions.

---

## Status

**Alpha (v0.2.4).** The representation layer (L4), schemas, reference engine, conformance suite, and adversarial tests are implemented. Negotiation (L6) and trust (L3) layers remain future work.

See `RELEASE_NOTES.md` for what is and is not working in the current release.

---

## Design principles

> **Reality Over Narrative**
>
> Representation should optimize for evidence and uncertainty, not persuasion.

Existing representation systems are optimized for narrative — resumes, job descriptions, LinkedIn profiles. CARP is built on the opposite premise: confidence over certainty, divergence as signal, transparency over persuasion.

See `docs/CARP-design-principles.md` for the full constitutional document.

---

## Governance

CARP is intended to be an open standard with no single controlling entity.

The specification is maintained under CC BY 4.0. Reference implementations are MIT licensed. Feedback via issues. As the project matures toward wider adoption, governance will transfer to an independent body.

---

## Why now

The infrastructure question — how do AI agents represent the entities they serve, and how do they exchange that representation safely — is being answered today by default, through ad hoc application logic that is not interoperable, not auditable, and not designed to handle the privacy and authorization requirements the problem demands.

CARP is an attempt to define that standard before the ecosystem calcifies around incompatible conventions.

See `docs/why-now.md` for the full argument.
