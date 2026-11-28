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

## Implementation and verification

| Task | Owner | Dependency | Deliverable | Verification |
| --- | --- | --- | --- | --- |
| [task] | [role] | [contract] | [bounded scope] | [invariant and check] |

Specify focused, integration, and runtime checks. Include error, stale-state, cancellation, and recovery cases relevant to the change. Record unresolved decisions and the architecture-readiness result.
