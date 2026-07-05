# Confidence-Aware Representation Protocol (CARP)
### Version 0.2 — Specification

---

## Status of This Document

**Version:** 0.2 (corresponds to engine release `v0.2.4-alpha`)
**Status:** Draft specification, canonical
**Repository:** `github.com/dehoyostc/agent-communication-protocol`
**License:** This specification's text is maintained under CC BY 4.0. Reference implementations (including this repository's `engine/`) are MIT licensed, per the repository's `LICENSE` file and `README.md`.

**This document replaces the previous `specs/CARP-v0.2.md`, which was an unrevised copy of the v0.1 Claim/Profile/Divergence/Disclosure spec under a renamed file. It described a different, superseded object model than the one actually implemented in `engine/engine.py` and defined in `schemas/`. This version describes what is actually shipped.**

For the conceptual design record of *why* the object model changed between v0.1 and v0.2, see `docs/CARP-v0.2-rationale.md`. For the object lifecycle and grounding model, see `docs/CARP-v0.2-lifecycle-grounding.md`. For unresolved design questions, see `docs/CARP-v0.2-open-questions.md`. This document is the normative summary of all three, plus the trust-model and documented-limitation additions below.

---

## 1. Core Principle

CARP does not attempt to determine whether a claim is true.

CARP communicates:

- What is being represented, and what kind of representational object it is (Evidence, Observation, Pattern, Claim, Constraint, or Divergence — see Section 2)
- How it was derived or grounded
- How strongly it is supported, and how stable that support is expected to be
- Whether conflicting representations exist
- What has not yet been assessed, versus what was assessed and withheld

> **The protocol is designed around epistemic transparency rather than certainty.**

### 1.1 Trust Model

**CARP makes honesty expressible and auditable. It does not make honesty guaranteed.**

The protocol defines structures — grounding references, privacy tiers, divergence objects, profile scope declarations, object lifecycle states — that make dishonest or incomplete representation *detectable* by a receiving agent or auditor with access to the full artifact set. It does not, and cannot, prevent a non-conforming implementation from omitting objects, mislabeling grounding, or fabricating evidential weight. Conformance is a property an implementation claims and can be audited against; it is not a property CARP enforces at the protocol level.

This is a documented trust assumption, not an oversight. L2 (Authentication) and L3 (Trust & Authorization) — see `docs/architecture-overview.md` — are not yet defined and will eventually reduce reliance on implementation honesty. Until then: **CARP's guarantee is legibility, not compliance.**

---

## 2. The Object Model

CARP v0.2 does not use a single atomic unit. v0.1 built everything from the Claim, which became overloaded — traits, preferences, hard boundaries, outcome patterns, document-extracted statements, and disagreements were all compressed into one object type, producing ambiguity in extraction, disclosure, and compatibility analysis (see `docs/CARP-v0.2-rationale.md` §1 for the full account).

CARP v0.2 separates representational knowledge into **seven first-class objects**:

| Object | Answers | Schema |
|---|---|---|
| **Evidence** | What source artifact exists? | `schemas/evidence.schema.json` |
| **Observation** | What discrete thing happened? | `schemas/observation.schema.json` |
| **Pattern** | What recurring, predictive tendency does the evidence support? | `schemas/pattern.schema.json` |
| **Claim** | What communicable assertion can be made? | `schemas/claim.schema.json` |
| **Constraint** | What boundary condition determines viability? | `schemas/constraint.schema.json` |
| **Divergence** | Where do two representational objects meaningfully conflict? | `schemas/divergence.schema.json` |
| **Profile** | What is the scoped, generated representation of an entity? | `schemas/profile.schema.json` |

These are **not** a mandatory derivation chain. A common flow is `Evidence → Observation → Pattern → Claim`, but a self-declared Claim may have no Observation behind it, and a Constraint may be a stated boundary with no evidence trail at all. CARP v0.2 uses explicit **grounding relationships** rather than a rigid hierarchy — every object should be able to answer *why does this object exist*, but not every object grounds the same way.

A non-ontology derived artifact, the **Discovery Signal** (`schemas/discovery-signal.schema.json`), exists outside the seven objects. It is a lossy, purpose-bound projection used to justify permissioned exchange — never treated as underlying knowledge in its own right.

### 2.1 Evidence

A source artifact or record that may ground other representational objects. Evidence does not interpret itself.

**Required fields:** `id`, `evidence_type`, `subtype`, `authored_by`, `extracted_at`, `privacy_tier`.
**Also defined:** `authored_at`, `extraction_confidence`, `temporal_scope`, `content_reference`, `source_excerpt`, `trust_level`, `lifecycle`.

### 2.2 Observation

A discrete, timestamped data point about an entity. Observations describe what happened; they do not generalize.

**Required fields:** `id`, `entity_id`, `observed_at`, `observation_type`, `description`, `privacy_tier`.
**Also defined:** `observed_by`, `context`, `evidence_refs`, `tags`, `lifecycle`.

Observations are usually private by default — they ground Claims and Patterns without being transmitted themselves (see Section 5).

### 2.3 Pattern

A generalization across Observations describing a recurring, predictive relationship between an entity, an environment, and an outcome.

**Required fields:** `id`, `entity_id`, `pattern_type`, `environment_profile`, `outcome_valence`, `outcome_description`, `evidential_weight`, `claim_stability`, `generated_by`, `generated_at`, `privacy_tier`.
**Also defined:** `evidence_count`, `observation_refs`, `evidence_refs`, `related_constraint_refs`, `lifecycle`.

Patterns are more predictive than static trait Claims — see `docs/CARP-v0.2-rationale.md` §4 for the design history — but may also be more sensitive, since a Pattern can reveal predictive behavioral structure a Claim alone would not (open question, see `docs/CARP-v0.2-open-questions.md` §1).

### 2.4 Claim

A communicable assertion about an entity. Claims are not necessarily true; they carry epistemic metadata rather than a truth value.

**Required fields:** `id`, `text`, `epistemic_origin`, `derivation_method`, `grounding`, `evidential_weight`, `claim_stability`, `generated_by`, `generated_at`, `privacy_tier`.
**Also defined:** `category`, `verification_status`, `evidence_count`, `evidence_summary`, `claim_scope`, `tags`, `expires_at`, `lifecycle`.

**Confidence is split into two distinct signals**, not one: `evidential_weight` (how well-supported is this right now) and `claim_stability` (how likely is it to remain true over time). A compensation floor may be highly evidenced (stated directly) but low-stability (circumstances change); a long-observed work pattern may be the reverse. See `docs/CARP-v0.2-rationale.md` §7.

#### 2.4.1 Documented Limitation: Cross-Agent Calibration and Claim Comparability

A confidence value from one agent is not necessarily comparable to the same value from another — calibration methods differ across implementations, and this version does not define a calibration standard (tracked as open question §6 in `docs/CARP-v0.2-open-questions.md`). Treat `evidential_weight` and `claim_stability` as agent-relative signals, not absolute, cross-agent-comparable measures. This same agent-relative caveat applies to `divergence_score` (Section 2.6) — a Divergence's magnitude estimate is meaningful within the generating agent's own scale, not necessarily across agents.

#### 2.4.2 Documented Limitation: Evidence-Count Calibration

`evidence_count` is unitless: this version does not define what constitutes one observation for counting purposes, so it cannot be independently verified by a receiving agent (related open question §7, Claim Stability). This is a known gap, not an oversight — future calibration standards are anticipated but not yet specified.

### 2.5 Constraint

A boundary condition determining whether an exchange remains viable. Constraints are evaluated, not weighed the way Claims are weighed — they are checked before compatibility scoring begins (see `docs/CARP-v0.2-rationale.md` §2, the River ↔ Arclight false-positive case that motivated this).

**Required fields:** `id`, `text`, `constraint_type`, `domain`, `firmness`, `generated_by`, `generated_at`, `privacy_tier`.
**Also defined:** `value`, `unit`, `grounding`, `linked_pattern_refs`, `effective_from`, `expires_at`, `lifecycle`.

The `environment_requirement` constraint type exists for cases where the absence of a required environment condition activates a severe negative Pattern — see `docs/CARP-v0.2-rationale.md` §3.

### 2.6 Divergence

A meaningful conflict between two representational objects. Divergences are diagnostic signals, not errors — one of CARP's most valuable outputs (see `docs/CARP-v0.2-rationale.md` §9).

**Required fields:** `id`, `divergence_type`, `object_a`, `object_b`, `divergence_score`, `status`, `interpretation`, `generated_by`, `generated_at`, `privacy_tier`.
**Also defined:** `salience`, `salience_context`, `generated_question`, `lifecycle`.

`object_a`/`object_b` may each be a Claim, Constraint, Pattern, Observation, Divergence, or Profile — not only Claim-vs-Claim.

**Divergence types:** `self_perception_gap`, `narrative_reality_gap`, `temporal_drift`, `document_conflict`, `cross_agent_conflict`.
**Status values:** `unresolved`, `acknowledged`, `transitional`, `aspirational`, `resolved`.

#### 2.6.1 Divergences as Signal — Necessary but Not Sufficient

An entity that surfaces Divergences with status `acknowledged`, `transitional`, or `aspirational` demonstrates a degree of epistemic honesty that internally-consistent-only profiles cannot demonstrate. However, disclosing a Divergence is **necessary but not sufficient** evidence of overall honesty — an implementation could surface one low-cost, flattering Divergence while omitting more damaging ones elsewhere. Receiving agents should weight a Divergence's signal value in proportion to how costly it appears to be for the party it reflects on; a Divergence that meaningfully complicates self-presentation carries more evidentiary weight than a trivial one. This is guidance for receiving-agent judgment, not a protocol-enforced score.

#### 2.6.2 Documented Limitation: Divergence Is Strictly Pairwise

`object_a`/`object_b` model only two-way conflict. Real-world conflicts are frequently n-ary (three or more mutually inconsistent objects) or involve an object conflicting with a conspicuous absence of expected information rather than another object. Pairwise decomposition of n-ary conflicts into multiple two-way Divergences is workable in practice, but should be understood as a deliberate simplification, not a claim that all real conflicts are naturally binary.

### 2.7 Profile

A scoped, agent-generated representation of an entity, declaring the agent's relationship to that entity.

**Required fields:** `protocol_version`, `profile_id`, `entity`, `generated_by`, `generated_at`, `agent_relationship`.
**Also defined:** `profile_scope`, `exchange_protocol`, `evidence`, `observations`, `patterns`, `claims`, `constraints`, `divergences`, `lifecycle`.

`agent_relationship` (`schemas/agent-relationship.schema.json`, required fields `relationship_depth`, `primary_observation_modes`) exists because a Profile generated by a two-year longitudinal personal agent and one generated by a thirty-second document extractor are epistemically different, even when they contain superficially similar Claims (see `docs/CARP-v0.2-rationale.md` §8).

`exchange_protocol.constraint_first` reflects the Constraint-before-Claims evaluation ordering that the engine enforces (Section 4).

---

## 3. Discovery Signal

Discovery Signals (`schemas/discovery-signal.schema.json`) are compiled, purpose-bound projections derived from Profile contents — used to justify a permissioned exchange, not to establish compatibility. They are intentionally lossy and are explicitly **not** treated as an ontology object in their own right, to avoid becoming a second, less-controlled form of public profile (see `docs/CARP-v0.2-rationale.md` §11).

**Required fields:** `signal_id`, `profile_id`, `generated_by`, `generated_at`, `purpose`, `signal_scope`.

---

## 4. Compatibility Evaluation

The reference engine (`engine/engine.py`) evaluates two Profiles and produces one of the following classifications: `good_match`, `bad_match`, `ambiguous_match`, `constraint_blocked`, or `insufficient_data`.

**Constraints are evaluated before Patterns or Claims.** This ordering is load-bearing, not incidental — it exists specifically because a false-positive scenario (River ↔ Arclight: a strong Discovery-level surface match that a hard compensation-Constraint violation should have blocked) showed that treating a hard boundary as "one tension among many" produces a misleading result. See `docs/CARP-v0.2-rationale.md` §2 and §12.

Full evaluation flow:

```
Discovery Signal → Potential Match → Permissioned Exchange
  → Constraint Check → Pattern/Claim Compatibility Analysis → Human Questions
```

---

## 5. Privacy and Disclosure Principles

### 5.1 Distilled Understanding, Not Raw Data

The protocol is designed to transmit distilled understanding, not raw context. Observations, which are typically private, ground Claims and Patterns that can be disclosed without exposing the underlying behavioral record. Every object carries a `privacy_tier`: `public`, `disclosable`, `guarded`, or `private`.

### 5.2 Entity Control

Entities own their Profiles. An agent generates and discloses a Profile only with that entity's authorization. `agent_relationship.entity_authorized` and `last_reviewed_by_entity_at` support this at the Profile level.

### 5.3 Profile Scope and Silence

A Profile's `profile_scope` declares `assessed_categories` and `unassessed_categories` so that silence in a category is not ambiguous between "assessed, no signal found" and "never assessed." This distinction — resolving what a Profile's silence means — remains an area of active refinement; see `docs/CARP-v0.2-open-questions.md` §9 for the current unresolved edge cases (in particular, distinguishing "assessed and withheld" from "not yet assessed" more granularly than the current two-array model does).

### 5.4 Documented Limitation: Obligation Contagion for Derived Claims

Where a receiving agent derives its own claims from a disclosed object before any future Disclosure/Exchange-layer expiry or purpose-binding mechanism is defined (see Section 7), the derived claim should be treated as inheriting the originating object's purpose and time constraints, and remaining subject to the same revocation. This is stated here as a conformance norm for implementers to anticipate now, even though it is not yet mechanically enforceable — no Disclosure object exists yet to attach expiry or purpose to. It will become a formal, checkable requirement once Section 7's Exchange layer is specified.

### 5.5 Documented Limitation: Authenticity Assumption

Identifiers such as `generated_by` and `authored_by` are bare strings. This version binds no cryptographic or otherwise independently verifiable authenticity to who generated or authored an object. Conforming implementations currently assume an honest, authenticated channel between communicating agents — this is a stated assumption (consistent with Section 1.1's Trust Model), deferred to L2 (Authentication) and L3 (Trust & Authorization), which are not yet defined (see `docs/architecture-overview.md`).

---

## 6. Object Lifecycle

Every CARP object may pass through some or all of: `created`, `grounded`, `reviewed`, `approved`, `disclosed`, `expired`, `revoked`, `revised`, `archived`. Objects also carry a `lifecycle.state` field (which additionally includes `superseded`), `version`, a bare `supersedes` reference, and standard timestamps (`created_at`, `updated_at`, `expires_at`, `revoked_at`).

Full lifecycle semantics — what each state means, what grounding requires, how revision and archival differ — are defined in `docs/CARP-v0.2-lifecycle-grounding.md`, which remains the authoritative document for this model. **Note:** richer supersession semantics proposed for a future revision (a `reason` enum distinguishing why an object was superseded, an explicit successor reference, and an accountable-authority field) are tracked as a planned enrichment of this existing `supersedes` mechanism, not yet part of this version's schemas or engine behavior.

---

## 7. What This Version Does Not Define

The following are explicitly deferred, not lost — each is tracked as a seed requirement for a future Exchange-layer (L5) specification:

- The Disclosure object itself: how a scoped release of Profile contents to another agent is structured, purpose-bound, and expiry-bound
- A confidence/evidential-weight filter on Disclosure, and its precedence relative to mandatory Divergence disclosure
- Transitive disclosure scope (what happens when a required Divergence references an object outside the originally requested scope)
- A formal purpose schema (currently, wherever purpose appears, e.g. Discovery Signal's `purpose` field, it is unconstrained free text)
- An `authorization_ref`-style consent record on Profile or a future Disclosure object, traceable by an auditor
- A required receiver-side disclosure ledger sufficient to honor expiry, revocation, and purpose binding
- A cross-disclosure consistency rule preventing an agent from disclosing a stale, superseded object to a new recipient without its supersession record

Also out of scope for this version, per Section 2's documented limitations: cross-agent confidence calibration standards, evidence-count calibration standards, and n-ary (non-pairwise) Divergence structures.

---

## 8. Conformance

Conformance is evaluated via the suite in `conformance/`: named fixture profiles (`conformance/fixtures/`) run through canonical pairwise comparisons (`conformance/tests/`) and 14 adversarial fixtures (`conformance/adversarial/`, AF-001 through AF-014) designed to probe specific failure modes — pattern-stuffing, orphaned divergence references, relationship-depth spoofing, clock manipulation, supersession reason semantics, and others. See `conformance/README.md` for structure and invocation, and `RELEASE_NOTES.md` for the current release's fix history.

---

## 9. Governance

CARP is an open standard. No single entity controls it. Changes to this specification require public notice and a comment period of no less than 30 days once governance transfers to an independent body (milestone TBD). Licensing: the specification text is CC BY 4.0; the reference implementation in this repository is MIT licensed (see `LICENSE`) — both already in effect, not TBD.

---

*End of CARP v0.2 Specification*
