# Confidence-Aware Representation Protocol (CARP)
### Version 0.2 — Specification

---

## Status of This Document

**Version:** 0.2 (corresponds to engine release `v0.2.5-alpha`)
**Status:** Draft specification, canonical
**Repository:** [CARP](https://github.com/dehoyostc/carp-protocol)

**License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the specification text and [MIT](../LICENSE) for code.

See the [design rationale](../docs/CARP-v0.2-rationale.md), [lifecycle model](../docs/CARP-v0.2-lifecycle-grounding.md) and [open questions](../docs/CARP-v0.2-open-questions.md) for background.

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
| **Pattern** | What relationship recurs across observations? | `schemas/pattern.schema.json` |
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

A Pattern describes a recurring relationship between an entity, an environment and an outcome across Observations.

**Required fields:** `id`, `entity_id`, `pattern_type`, `environment_profile`, `outcome_valence`, `outcome_description`, `evidential_weight`, `claim_stability`, `generated_by`, `generated_at`, `privacy_tier`.
**Also defined:** `evidence_count`, `observation_refs`, `evidence_refs`, `related_constraint_refs`, `lifecycle`.

The reference evaluator uses Patterns to compare environments. **Predictive accuracy remains untested**, including whether Patterns predict outcomes better than static trait Claims. Patterns may reveal sensitive details about when a person struggled or thrived. See the [design rationale](../docs/CARP-v0.2-rationale.md#4-why-patterns-became-first-class-objects) and [disclosure questions](../docs/CARP-v0.2-open-questions.md#1-pattern-disclosure-authorization).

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

A boundary condition determining whether an exchange remains viable. The evaluator checks constraints before scoring patterns. See [the River and Arclight example](../docs/CARP-v0.2-rationale.md) for the motivation.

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

The [reference evaluator](../engine/engine.py) reads two supplied Profiles. It excludes inactive records, checks Constraints, compares Patterns where appropriate, then generates explanations and questions. It uses Claims for explanation only.

A failed hard Constraint yields `constraint_blocked` with a null score and zero Pattern comparisons. When no comparable Patterns remain and no hard Constraint blocks the comparison, the result is `insufficient_data`. Scored comparisons can produce `good_match`, `moderate_high_with_tensions`, `ambiguous_match` or `bad_match`.

The reference implementation uses application-specific heuristics. Its scores have no established predictive calibration. Discovery and permissioned exchange are outside this local evaluation.

---

## 5. Privacy and Disclosure Principles

### 5.1 Distilled Understanding, Not Raw Data

The protocol is designed to transmit distilled understanding, not raw context. Observations, which are typically private, ground Claims and Patterns that can be disclosed without exposing the underlying behavioral record. Each Evidence, Observation, Pattern, Claim, Constraint and Divergence carries a `privacy_tier`: `public`, `disclosable`, `guarded`, or `private`.

### 5.2 Entity Control

Entities own their Profiles. An agent generates and discloses a Profile only with that entity's authorization. `agent_relationship.entity_authorized` and `last_reviewed_by_entity_at` record declarations at the Profile level. The evaluator cannot verify consent or enforce these labels.

### 5.3 Profile Scope and Silence

The optional `profile_scope.category_status` array records what a missing or present category means. For example, this Profile fragment records two different reasons for missing information.

```json
{
  "profile_scope": {
    "category_status": [
      {"category": "compensation", "status": "declined"},
      {"category": "location", "status": "unknown"}
    ]
  }
}
```

| Status | Meaning | Reference warning reason for a critical category |
| --- | --- | --- |
| `declined` | The person or organization chose to withhold the information. | `declared_declined` |
| `unknown` | The agent lacks information. | `declared_unknown` |
| `disclosed` | The information was provided. | None |
| `not_applicable` | The category does not apply in this context. | None |

An explicit entry takes precedence for its category only. Other categories use the existing `assessed_categories` and `unassessed_categories` arrays. The evaluator flags explicitly unassessed critical categories as `declared_unassessed`. It also flags patterns, constraints and work style as `not_declared_assessed` when neither array accounts for them.

In the reference evaluator, each critical scope gap reduces pre-clamp compatibility confidence by 0.03 when patterns are compared. This includes both refusals and unknowns. The two reasons remain distinct in the output. Applications should respect an explicit refusal when choosing follow-up questions. See [AF-015](../conformance/adversarial/AF-015-declined-vs-unknown-category-status/).

### 5.4 Documented Limitation: Obligation Contagion for Derived Claims

Where a receiving agent derives its own claims from a disclosed object before any future Disclosure/Exchange-layer expiry or purpose-binding mechanism is defined (see Section 7), the derived claim should be treated as inheriting the originating object's purpose and time constraints, and remaining subject to the same revocation. This is stated here as a conformance norm for implementers to anticipate now, even though it is not yet mechanically enforceable — no Disclosure object exists yet to attach expiry or purpose to. It will become a formal, checkable requirement once Section 7's Exchange layer is specified.

### 5.5 Documented Limitation: Authenticity Assumption

Identifiers such as `generated_by` and `authored_by` are bare strings. This version binds no cryptographic or otherwise independently verifiable authenticity to who generated or authored an object. Conforming implementations currently assume an honest, authenticated channel between communicating agents — this is a stated assumption (consistent with Section 1.1's Trust Model), deferred to L2 (Authentication) and L3 (Trust & Authorization), which are not yet defined (see `docs/architecture-overview.md`).

---

## 6. Object Lifecycle

Every CARP object may pass through some or all of: `created`, `grounded`, `reviewed`, `approved`, `disclosed`, `expired`, `revoked`, `revised`, `archived`. Objects also carry a `lifecycle.state` field (which additionally includes `superseded`), `version`, a bare `supersedes` reference, and standard timestamps (`created_at`, `updated_at`, `expires_at`, `revoked_at`).

The seven core schemas support `lifecycle.supersedes`, `superseded_by`, `reason`, `reason_note`, `authority` and `effected_at`. The four named reasons are `evidence_revision`, `error_correction`, `entity_change` and `authority_override`.

When a successor names the earlier record in `lifecycle.supersedes`, the evaluator excludes the earlier record and reports an `object_superseded` warning. It reads the reason and authority from the successor when available. A record explicitly marked `superseded` also drops out of evaluation, even if the successor is absent. Compare [AF-007](../conformance/adversarial/AF-007-superseded-stale-pattern/) and [AF-014](../conformance/adversarial/AF-014-authority-override-supersession/).

See the [lifecycle and grounding model](../docs/CARP-v0.2-lifecycle-grounding.md) for the design background.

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

Conformance is evaluated via the suite in `conformance/`: named fixture profiles (`conformance/fixtures/`) run through canonical pairwise comparisons (`conformance/tests/`) and 15 adversarial fixtures (`conformance/adversarial/`, AF-001 through AF-015) designed to probe specific failure modes — pattern-stuffing, orphaned divergence references, relationship-depth spoofing, clock manipulation, supersession reason semantics, and others. See `conformance/README.md` for structure and invocation, and `RELEASE_NOTES.md` for the current release's fix history.

---

## 9. Governance

CARP is an open draft. The proposed governance model calls for public notice and a comment period of at least 30 days for specification changes once governance transfers to an independent body. The timing of that transfer remains open.

The specification text is licensed under CC BY 4.0 and the code under [MIT](../LICENSE).

---

*End of CARP v0.2 Specification*
