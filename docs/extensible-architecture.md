# Stable core and extensible feature modules

English | [简体中文](../zh-CN/docs/extensible-architecture.md)

A normal feature addition should change the module that owns the feature and its declaration, plus its tests and any real user interface. It should not require adding the same business-specific branch to a central dispatcher, transport bridge, planner, and persistence adapter.

These rules elaborate A01–A06 of the [core standard](standard.md) and are assessed through G2, G3, and G5 of the [quality gates](quality-gates.md). They apply wherever a project has shared infrastructure and multiple features. A small application can satisfy them with a few modules and an explicit registration table; a runtime plugin loader or separate service is not required.

The goal is predictable change scope, not a promise that central code never changes. A core defect, new trust boundary, incompatible protocol, or new shared lifecycle requirement may justify a core change. State that reason and test the affected consumers.

## S01 Separate shared mechanisms from feature decisions

The stable core MUST own only mechanisms that apply across features: routing through an agreed contract, enforcing host security policy, managing shared execution budgets, and providing lifecycle or transport services. Feature-specific business choices, entity rules, field meaning, and success criteria MUST remain with the feature owner.

| Area | Owns | Must not become |
| --- | --- | --- |
| Core and generic gateway | Validated dispatch, shared policy, transport and resource limits | A collection of branches for every business feature |
| Feature module | Its contract, application behavior, verification, recovery and data lifecycle | An independent copy of the common executor |
| Port and adapter | An explicit dependency interface and its platform implementation | A second source of business rules |
| Composition root | The startup location that constructs dependencies and registers approved modules | A place to execute feature business logic |
| UI or external client | Presentation, input adaptation and consumption of published results | The authority that redefines feature success |

State the responsibilities of a proposed core abstraction. If its explanation depends on the name of one feature, first consider whether it belongs inside that feature.

## S02 Give each feature a complete owner

A feature module MUST keep its own declaration and relevant implementation close together: input/output contracts, application operation, domain rules, verifier, recovery policy, adapters, and tests. Use separate files only where the responsibility warrants them. Shared execution remains shared; the module supplies behavior through the existing execution contract.

Expose a narrow public interface. Consumers MUST NOT import a feature's private storage, mutable state, or internal handlers. Cross-feature work uses declared application ports or a named orchestration owner. Avoid circular feature dependencies and mutable global registries accessible from arbitrary modules.

Dependencies are supplied explicitly at composition time. A feature must not silently find “the current” user, page, database, or operation through a global singleton. Its state and resource cleanup remain scoped to the right lifetime.

## S03 Declare capabilities once and derive their consumers

Within one ownership boundary, maintain one authoritative declaration for each extensible capability. A declaration MUST include a stable semantic identifier, version or compatibility rule, supported input/output contract, and its implementation binding. Effectful or remotely exposed capabilities also declare the applicable permissions, risk, timeout, size/concurrency limits, retry and idempotency semantics, and exposure policy.

Derive catalogs, discoverable schemas, routing bindings, and related capability flags from those declarations where applicable. Do not maintain parallel hand-written method lists in every layer. If clients need different metadata shapes, project them from the authoritative declaration; do not copy and independently edit the business contract.

Generated files may change when a declaration changes. That is expected derivation, not a reason to hand-edit generated outputs. Verify generation is reproducible and consistent with the owning declaration.

Independent products can own different local models. Coordinate only the actual wire boundary; this rule does not require copying feature directories between repositories.

## S04 Route through a generic validated path

```text
UI / API / agent adapters
          │
          ▼
application port or generic gateway
          │  resolve approved declaration; validate identity, input and limits
          ▼
registered feature operation
          │  enforce business preconditions; execute through shared owners
          ▼
feature verifier → canonical outcome → channel-specific presentation
```

An existing gateway MUST resolve an approved identifier to its registered operation without adding a feature-specific switch for every extension. The feature still performs final business validation. Transport code preserves the full typed result and does not infer success from payload shape or rewrite the owner's outcome.

Internal consumers SHOULD call the neutral application port directly when no transport boundary is needed. They must not depend on an external tool protocol solely to reuse behavior. UI, external clients, automated execution, and recovery continue to share the same feature owner.

An exhaustive switch over a genuinely closed domain state machine can be correct. The prohibited pattern is repeated business-method branching in infrastructure that is supposed to support extension; do not replace clear domain code with an indiscriminate registry.

## S05 Keep registration explicit and secure

Static registration at startup is sufficient. One explicit import and registration entry in a composition root is an acceptable integration change. Build-time generation is also valid. Runtime discovery is optional and justified only by a real deployment or lifecycle need; do not scan arbitrary directories or execute untrusted modules to avoid editing a registry.

Registration MUST detect duplicate identifiers, incompatible contracts, and missing required bindings. Required module failures prevent readiness; optional module failures disable that module with an explicit status, according to documented startup policy. Never silently replace one registration with another or advertise an unavailable operation as executable.

A module declaration requests capability; it does not grant itself authority. Effective access is the intersection of trusted host policy, actor/resource permissions, and declared capability limits. Unknown, unexposed, unauthorized, or incompatible operations are rejected before side effects. Validate outputs and sensitive-data boundaries as well as inputs.

For dynamic catalogs, bind calls to the correct instance and contract revision or equivalent freshness check. Reconnection, replacement, or upgrade must not dispatch a stale request against a different contract. Removing a module must drain or reconcile its in-flight operations under bounded lifecycle rules. Do not add hot reload if the project does not need it.

## S06 Classify and justify the expected change footprint

Before implementation, list the modules expected to change and classify each as feature implementation, declaration, composition, generated output, consumer UI, or core mechanism. Explain any core change through a shared invariant or missing extension contract.

| Change | Expected scope | Evidence required for broader scope |
| --- | --- | --- |
| Add behavior under an existing extension contract | Feature owner, declaration, tests; relevant UI and registration | Why the current contract cannot express the behavior safely |
| Add a UI for an existing operation | UI adapter and presentation tests | Why business semantics need to change |
| Add a platform implementation of an existing port | Platform adapter, composition and boundary tests | Why the neutral port must change |
| Change a shared protocol, invariant or lifecycle | Core contract plus affected consumers and migration | Version/compatibility decision and cross-consumer verification |
| Fix a shared infrastructure defect | Responsible core owner and regression tests | Failure evidence and restored invariant |

Core changes MUST NOT be disguised as harmless registration edits. Conversely, a required security or correctness repair must not be deferred merely to claim “zero core changes.” Count and explain changed responsibilities; file count alone is not an architecture metric.

## S07 Prove extension without modifying the shared implementation

For an extension-point change, tests MUST register a minimal test capability through the same composition and dispatch path used by real modules. Confirm it is discoverable where applicable and can execute without editing the shared dispatcher or adding a method-specific transport handler. This is a behavioral test, not a mocked registry lookup alone.

Cover duplicate registration, unknown or disabled operations, malformed input, denied permissions, incompatible versions, preserved results, and relevant timeout, cancellation, retry and removal behavior. For cross-process contracts, exercise serialization and the actual integration boundary. Rerun representative existing modules to detect compatibility regressions.

Use architecture checks for forbidden dependency directions, private-module imports, declaration/handler parity, and generated metadata drift where feasible. A checker needs a justified scope; a text search that bans every `switch` or core-file edit cannot prove sound architecture.

This documentation kit describes those checks; its own document validator does not run an application's extension conformance tests.

## S08 Evolve the core deliberately and coordinate ownership

When several features repeatedly need the same workaround, inspect the shared assumption and abstraction boundary. Generalize a proven common requirement into a versioned core contract, migrate affected consumers, and remove redundant special cases. Do not create one abstract framework for hypothetical future features.

A core contract change MUST record its owner, motivation, alternatives, affected consumers, compatibility strategy, tests, rollout, and rollback or forward repair. Additive declarations under an existing contract do not require inventing a new protocol version.

For parallel work, agree on the extension contract first. Assign feature owners separate scopes and make one integrator responsible for composition and generated outputs. Feature agents may not independently change the shared protocol to accommodate their module. Integrate the declarations and run conformance checks against the combined revision.

See the [worked export-module example](../examples/extensible-export-module.md) and capture the change footprint in the [technical design template](../templates/TECHNICAL-DESIGN.md).
