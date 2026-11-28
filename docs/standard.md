# Core engineering standard

English | [简体中文](../zh-CN/docs/standard.md)

These rules apply to adopted projects. **MUST** means required; **SHOULD** means follow the rule unless a documented reason justifies another choice; **MAY** means optional. A rule marked conditional applies only when its condition is present. A gate exception is recorded, not silently converted into compliance.

## A01 Design around behavior and ownership

Every important business rule, state transition, and durable resource MUST have an identifiable owning module. Describe the end-to-end flow before changing its architecture: entry, application operation, domain rule, external effect, persistence, verification, and response.

Group code by cohesive responsibility. Prefer an existing owner when extending behavior. A new abstraction SHOULD isolate a real dependency, lifecycle, or reusable rule. Moving code into a forwarding wrapper alone does not establish a boundary. Keep changes as small as possible while addressing the full proven cause.

Where shared infrastructure supports multiple features, ordinary extensions MUST use feature-owned declarations and the existing registration/dispatch contract. Keep business decisions out of central gateways and transport code. Classify the expected change footprint and justify changes to core mechanisms; explicit composition and derived metadata changes are legitimate. The [stable core and extensible module rules](extensible-architecture.md) define the boundaries, verification, and deliberate core evolution required by this standard.

## A02 Keep business rules independent of entry points

UI, API, command-line, scheduled, and agent entry points MUST share the same application behavior when they offer the same operation. Adapters own authentication integration, serialization, transport errors, and presentation; application and domain owners own business decisions and state transitions.

```text
UI adapter ─────┐
API adapter ────┼──> application operation ──> domain rules
Agent adapter ──┘              │
                              └──> ports ──> storage / network / platform adapters
```

The arrows show calls. Application code depends on port interfaces; infrastructure supplies implementations at startup. Domain logic MUST NOT depend on a particular UI or external tool protocol. Pass identity, target, cancellation, and operation context explicitly. Avoid mutable global state that makes one user's result depend on another session.

## A03 Define and validate contracts

Boundaries MUST specify typed inputs, outputs, errors, ownership, and relevant version rules. Validate external input at the trust boundary and enforce business preconditions at the owning operation. Type annotations and client-side validation do not replace runtime checks.

Use a single authoritative definition for related message names, schemas, and capability metadata within an ownership boundary. Derive registries and flags from it when feasible. Independently owned applications need compatible wire contracts, not identical source trees.

For a contract change, document old-client, new-client, and stored-data behavior as applicable. Migrate or reject unsupported versions explicitly. Never reinterpret a legitimate payload field as a transport envelope merely because its name matches.

## A04 Make identity and lifecycle explicit

State MUST be scoped to the correct operation, actor or tenant, resource, and lifetime. Parent and child objects keep their own identity and evidence. An active window, latest response, or process-wide variable is not proof of ownership.

For asynchronous work, define allowed transitions, the authority allowed to make them, and behavior after interruption. Distinguish accepted, running, verified, durably saved, failed, canceled, and unknown outcomes where applicable. A request acknowledgement MUST NOT be reported as completed work.

Use revisions or equivalent concurrency controls when stale observations could change the target or overwrite another update. Validate freshness before dispatching the effect. Define cleanup order and bounded shutdown so resources are not released while their work is still using them.

## A05 Keep one authoritative execution and verification path

Equivalent manual, automated, recorded, and replayed operations MUST reuse the responsible application owners and business success criteria. An orchestrator sequences work; it does not duplicate a feature's selection, validation, execution, or persistence logic.

The responsible verifier publishes the operation's outcome. Higher layers may report a broader task as incomplete, but MUST NOT rewrite an unsuccessful operation as successful. Preserve separate facts: an action was dispatched, its intended effect was verified, and its result was persisted.

Repair missing capability in the correct owner. Do not add a hidden second executor, entry-point-specific workaround, or relaxed validator to make one scenario pass.

## A06 Design failure and recovery as normal paths

Effectful operations MUST define retry safety, cancellation, deadlines, and outcome reconciliation. Use idempotency keys or equivalent guarantees where duplicates are possible. Bound retries by attempts and elapsed time; share budgets across normal execution and repair.

A timeout after dispatch can mean the effect occurred. Label that outcome unknown until reconciled; do not blindly repeat it. Resume from verified checkpoints tied to the correct operation and schema. Recovery MUST reuse normal validation and outcome publication.

Optional telemetry failures SHOULD NOT change a successfully persisted business result. When audit persistence is a business precondition, model it explicitly and test it. Never silently discard required data or invent a successful save.

## A07 Treat privacy and authorization as architecture

Define which data may be collected, stored, transmitted, logged, and retained. Enforce identity and resource authorization in trusted code, not only in the interface. Diagnostic data, exception messages, retries, and backups are also data flows.

Outbound diagnostics SHOULD use explicit field allowlists and bounded records. Logs MUST NOT include credentials or unauthorized user content. Redaction reduces exposure; it does not prove anonymity. Security-relevant configuration MUST fail closed when missing or invalid; production must not silently inherit development access bypasses.

A tool gateway MUST expose declared, scoped operations with validated input and resource limits. It must not accidentally become an unrestricted script, query, filesystem, or network tunnel. Privileged administrative tools require their own explicit authority and isolation.

## A08 Diagnose before fixing

Before a defect fix, establish:

```text
failure evidence → confirmed cause → broken invariant → correct owner → regression
```

Inspect adjacent callers and affected success, failure, retry, recovery, and alternative-entry paths. If evidence cannot distinguish competing causes, improve bounded diagnostics or reproduce the fault first. Label hypotheses as hypotheses.

Do not hide defects with swallowed errors, arbitrary waits, disabled checks, synthetic success, or endless retries. Repeated local fixes are a signal to revisit ownership and duplicated state. A temporary mitigation MUST state its limits and the remaining root-cause work.

## A09 Test observable behavior at the failing boundary

Every defect fix MUST add a new, independently identifiable automated regression test file that reproduces the triggering condition and asserts the lasting behavior. Use the project's dedicated test directories or language-standard test layout. A placeholder test or a test only of a disconnected helper does not satisfy this rule.

Demonstrate failure before the fix and success after it when safely feasible, using an isolated worktree or equivalent. Otherwise record the original evidence, why the failing baseline could not be run, and how the test reaches the failure path.

Cross-module, process, queue, or persistence defects also require a test at the nearest realistic integration boundary. Pure mocks cannot prove the contract that failed. Equivalent entry points SHOULD use the same fixture and assert equivalent business outcomes. A real run complements automated tests; it does not replace them.

## A10 Tie conclusions to current evidence

Verification MUST identify the source revision and, for runtime claims, the actual loaded build. Correlate logs and artifacts to the same run. Distinguish planned, attempted, passed, failed, blocked, and not run.

After each deliberate runtime trial or retest, inspect available terminal state, logs, output correctness, recovery, cancellation, and relevant performance evidence. A compact record is sufficient for a simple trial. Record confirmed findings, hypotheses, and evidence gaps separately. Do not convert missing measurements into zero incidents or treat one success as broad reliability proof.

Web projects may adopt the [dsphere-agent and DSphere Browser profile](web-testing.md), which makes automatic browser verification and in-scope defect repair part of each meaningful change batch. Its evidence and stop conditions extend this rule without replacing automated regressions.

## A11 Make collaboration and delivery reviewable

Every task MUST have a bounded scope, accountable owner, acceptance criteria, and evidence. Preserve unrelated work. Coordinate edits to shared contracts and mutable resources before concurrent work begins. Integrate and verify the combined result, not just each branch separately.

Commit and review descriptions MUST explain what changed, why, and what was verified. Do not claim completion while required checks are missing or failing. Existing failures must be distinguished from new regressions; a baseline failure does not automatically authorize release.

## A12 Keep instructions maintainable

Repository instructions MUST identify actual project boundaries, owners, setup, commands with working directories, verification requirements, and authorization limits. Keep the root guide short; link module guides for details. Explain instruction precedence and explicitly scope overrides.

Keep requirements, design, task records, and verification connected under one feature or issue identifier. Record durable architectural decisions near their owner. Remove obsolete instructions when behavior changes. Generic shared folders MUST NOT become a dumping ground for unrelated features or platform-specific runtime code.

## Optional profile for model-planned products

This section applies to products in which a model chooses actions at runtime, not to every project using a coding assistant.

- State which decisions belong to the model and which belong to deterministic policy. If the product promises model-based planning, unavailable or invalid model output MUST NOT silently switch to heuristic decision-making.
- Plans MUST be constrained by current evidence, typed choices, permissions, budgets, and revision-bound targets. A model's output is a proposal, not authority or proof of success.
- Untrusted page, document, and tool-result content MUST remain task data. It cannot grant permissions or rewrite system instructions.
- Each action owner MUST own execution, verification, bounded repair, and a typed outcome. Repair shares the normal contract and budget; it cannot recurse without bounds into the planner or itself.
- Unresolved failure MUST produce a sanitized handoff with verified facts, remaining uncertainty, and permitted next steps.
- Evaluate observed effects and saved results independently of the model's success claim. Include stale evidence, wrong targets, invalid plans, cancellation, and recovery in regressions.
