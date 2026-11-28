# Technical design

English | [简体中文](../zh-CN/templates/TECHNICAL-DESIGN.md)

- Task and requirements: [references].
- Baseline and scope: [revision and affected modules].
- Technical owner: [role].

## Flow and ownership

Describe entry → application → domain → effect → storage → verifier → response. Show dependency direction. Identify the owner of every changed rule, state transition, and resource.

## Invariants and contracts

- Invariants that must hold: [statements].
- Inputs, outputs, errors, permissions, versions, and resource limits: [contracts].
- Identity, relationships, revisions, concurrency, and state transitions: [model].
- Success, persistence, cancellation, retries, unknown outcomes, and recovery: [semantics].
- Privacy, logging, retention, and trust boundaries: [rules].

## Design decision

- Proposed change and affected entry points: [description].
- Alternatives and tradeoffs: [comparison].
- Existing owner reused and coupling removed: [explanation].
- Why new abstractions are necessary, if any: [reason].
- Compatibility, migration, rollout, and rollback: [steps].

## Extension contract and change footprint

For extensions, identify the feature owner, public contract, authoritative declaration, registration or composition point, injected dependencies, and generated consumers. If no extension boundary is involved, state why this section is not applicable.

| Module or path | Classification | Why it changes | Preserved contract or invariant | Verification |
| --- | --- | --- | --- | --- |
| [path] | [feature/declaration/composition/generated/UI/core] | [reason] | [guarantee] | [check] |

- Existing extension point and why it suffices, or missing shared contract: [evidence].
- Expected unchanged generic gateway, transport, and execution responsibilities: [scope].
- Core changes, if any: [invariant, alternatives, owner, version/compatibility decision, migration and rollback].
- Registration conflicts, unavailable modules, permissions and applicable lifecycle handling: [rules].
- Conformance evidence: [real registration/dispatch, rejection cases, preserved results, and existing-consumer checks].
- Final diff versus expected footprint, including generated outputs: [review result].

## Implementation and verification

| Task | Owner | Dependency | Deliverable | Verification |
| --- | --- | --- | --- | --- |
| [task] | [role] | [contract] | [bounded scope] | [invariant and check] |

Specify focused, integration, and runtime checks. Include error, stale-state, cancellation, and recovery cases relevant to the change. Record unresolved decisions and the architecture-readiness result.
