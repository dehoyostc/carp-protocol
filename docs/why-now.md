# Why represent uncertainty explicitly?

A candidate tells an agent, “I thrive in collaborative team environments.” The same profile records repeated poor outcomes in settings with constant interaction. A short summary could easily pick one of those accounts and discard the other.

In [AF-006](../conformance/adversarial/AF-006-contradictory-profile/), the evaluator keeps the self-description as a **Claim**, the observed outcome as a **Pattern** and the conflict as a **Divergence**. It uses the pattern for scoring. The conflict generates a question a person can investigate. For example, does the candidate do better with written feedback than with live group work?

That distinction matters when one system interprets evidence and another uses its interpretation. The receiving system should be able to identify the source of a conclusion, see what would change it and know when to ask a question.

## Where CARP fits

Several projects address related parts of this problem.

| Area | Related work | Connection to CARP |
| --- | --- | --- |
| Agent discovery and communication | [A2A](https://a2a-protocol.org/latest/specification/) defines agent cards and task interactions. [NANDA](https://arxiv.org/abs/2507.14263) proposes an index and verifiable AgentFacts. [ERC-8004](https://eips.ethereum.org/EIPS/eip-8004) describes registries for agent identity, reputation and validation. | CARP focuses on what an agent says about the person or organization it represents. |
| Portable memory | [Portable Agent Memory](https://arxiv.org/abs/2605.11032) describes transferring memory with provenance and scoped access. [Engram](https://engramspec.org/) defines a portable context envelope. | A CARP profile represents a selected view of an entity. The v0.2 specification leaves memory storage and transport to other systems. |
| Claims and contradictions | [OpenClaw Memory Wiki](https://docs.openclaw.ai/plugins/memory-wiki) records claims and sources and surfaces contradictions. | CARP expresses a conflict as a separate object with references to both sides and a resolution status. The evaluator can turn it into a question. |
| Revising beliefs | [Truth maintenance](https://www.sciencedirect.com/science/article/pii/0004370279900080) tracks reasons for beliefs. [AGM belief revision](https://plato.stanford.edu/entries/logic-belief-revision/) studies how beliefs change in response to new information. | CARP can record which representation replaced an earlier one and why. It leaves the reasoning process to the producing system. |

These are points of comparison. CARP has no tested integration with these projects.

## What would count as better behavior?

Give independent implementations the same evidence as prose and as a structured profile. Measure how often they mistake missing information for agreement, use a superseded claim or miss a hard requirement. Include cases where the right answer is to ask a person.

The [current tests](../conformance/README.md) establish how one evaluator responds to synthetic inputs. Whether the format improves downstream decisions compared with a simpler summary remains an open question.

[Repository overview](../README.md) · [Specification](../specs/CARP-v0.2.md)
