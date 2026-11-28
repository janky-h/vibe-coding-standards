# Quality gates

English | [简体中文](../zh-CN/docs/quality-gates.md)

A gate is a decision backed by evidence. A checklist entry without an artifact, observed result, or explicit reason is not a passing gate. The [core standard](standard.md) defines the underlying rules.

## Gate decisions

Use **PASS**, **FAIL**, **BLOCKED**, **NOT APPLICABLE**, or **EXCEPTION**. PASS requires evidence. NOT APPLICABLE requires a reason. BLOCKED means required evidence or a decision is unavailable. EXCEPTION means an authorized person explicitly accepted a documented deviation; it is not a normal pass.

A solo maintainer can hold several roles. They must still distinguish implementation from review and record that no independent reviewer was available. Teams SHOULD use an independent reviewer for authorization, data migration, concurrency, and other high-impact changes.

| Gate | When it applies | Required evidence | Accountable role | Stop condition |
| --- | --- | --- | --- | --- |
| G0 Scope and authority | Every task, before changes | Classification, relevant instructions, working-tree baseline, scope, permissions, owners | Task owner | Destructive conflict, missing authority, or material ambiguity |
| G1 Product readiness | New or intentionally changed product behavior | Complete brief, acceptance criteria, permissions, interface sketches if applicable, resolved implementation-changing questions | Product decision-maker | Unspecified behavior, unresolved product decision, or inconsistent requirements |
| G2 Architecture readiness | Code or contract changes | End-to-end flow, owner, invariants, contracts, lifecycle, failure handling, test plan, extension contract and change footprint; defect causal chain when applicable | Technical owner | Unsupported cause, duplicate execution path, or undefined ownership |
| G3 Implementation verification | Before integrating a code change | Relevant type/lint/build results, automated tests, compatibility checks; new regression file for every defect | Implementer and reviewer | Relevant checks fail or required tests were not run |
| G4 Runtime evidence | Changes dependent on runtime wiring, platform, persistence, or deployment | Loaded build identity, actual boundary exercise, same-run evidence, persisted result where relevant, recovery checks | Verification owner | Wrong build, unknown material outcome, or untested failing boundary |
| G5 Integration readiness | Before merging | Reviewed combined diff, resolved contract conflicts, integrated revision checks, complete change description | Integrator | Only branch-local evidence exists after material integration changes |
| G6 Release readiness | Before publishing or deploying | Exact artifact, required prior gates, rollout and migration checks, monitoring, rollback or forward-repair procedure | Release owner | Missing authority, unsafe migration, unresolved required gate, or artifact mismatch |
| G7 Completion | When declaring the task done | Verification report, honest limitations, updated docs, owned resource cleanup | Task owner | Missing required evidence or unsupported completion claim |

G1 does not apply to a pure refactor or a defect that restores an established requirement. G2–G4 may be not applicable to prose-only changes; document accuracy and privacy checks still apply. G6 is not applicable when delivery stops at a local draft. “Implemented,” “verified,” “merged,” and “released” MUST remain separate status claims.

## Minimum product readiness

- Problem, users, goals, non-goals, and scope are explicit.
- Every critical or important requirement has a use case and Given/When/Then acceptance criterion.
- Each changed interface includes a sketch plus element meanings, defaults, validation, permission, visibility, enablement, and feedback rules.
- Loading, empty, success, failure, partial completion, cancellation, and unauthorized states are covered where applicable.
- Data meaning, security, compatibility, recovery, nonfunctional limits, and rollout have decisions or justified not-applicable entries.
- Open questions have decision owners and deadlines. Questions that change implementation are resolved before dependent work starts.
- The brief is versioned, and any required external collaboration copy has been read back and checked.

## Stable core and extension gate

Apply the [S01–S08 architecture rules](extensible-architecture.md) whenever a feature extends shared infrastructure. At G2, identify the feature owner, authoritative declaration, injected ports, registration mechanism, expected changed responsibilities, and any justified core-contract change. An ordinary feature that requires repeated business-specific branches in central routing, transport, or execution fails G2 until the ownership or extension contract is corrected.

At G3, compare the actual diff with that expected footprint. Require evidence that the feature can register and execute through the existing generic path, with declaration/handler consistency and representative existing-feature compatibility checks. When the extension point itself changes, the conformance test must exercise real composition and dispatch, including relevant rejection and lifecycle cases. Generated output changes must trace back to their declarations.

At G5, verify the combined registrations, contracts, and generated artifacts after integration. A manual registration entry is allowed; an unexplained shared-core branch is not. Necessary core changes require a recorded invariant, compatibility or migration decision, and affected-consumer tests. Do not weaken security or build a parallel executor just to claim that the core was unchanged.

## Minimum defect verification

- A new identifiable regression file reaches the original trigger and asserts the invariant.
- The test fails before the fix and passes afterward where safely feasible; otherwise the report explains the evidence and limitation.
- Integration coverage exercises the actual failed boundary when the defect crosses one.
- Shared fixtures compare equivalent entry points when channel consistency is affected.
- Relevant retry, cancellation, recovery, permission, and stale-state cases are covered.
- Original failure evidence and current verification belong to identified revisions and runs.

A defect is not complete merely because the reported symptom disappeared once.

## Conditional web application gate

When the [DSphere test and repair profile](web-testing.md) is adopted, G4 requires dsphere-agent MCP and DSphere Browser execution of the affected acceptance cases against the final loaded application revision. Missing installation, login, browser access, or build evidence means BLOCKED, not PASS. Follow the [installation guide](dsphere-agent-installation.md) for setup.

Confirmed in-scope defects automatically enter the diagnosis, new-regression, owner-fix, rebuild, and retest loop. G3 requires the new tests; G4 requires browser retest evidence; G5 repeats affected checks after integration. Record the configured finite budget and each iteration. Budget exhaustion or an unresolved required case leaves the gate incomplete. Do not reduce coverage or replace the browser silently to obtain a pass.

## Exceptions

Do not weaken a check, suppress an assertion, or change the success definition to avoid a gate. An exception record MUST state:

1. The exact gate and unmet condition.
2. Why it cannot currently be satisfied and the impact of proceeding.
3. Compensating evidence or a narrower safe delivery scope.
4. The authorized decision-maker and explicit decision.
5. A follow-up owner, deadline, and closure criterion.

An agent cannot approve its own exception. If a defect cannot technically be tested automatically, propose the closest automated alternative and obtain an explicit decision before substituting manual evidence. Missing access or a slow test is not proof that automation is impossible.

An exception cannot manufacture permission, turn unknown output into verified output, or justify fabricated evidence. Do not present exception-based delivery as full compliance. Urgent mitigation remains labeled as mitigation until the root-cause work is verified.

## Enforcement

Automate objective checks in the adopting project's CI: compilation, types, tests, dependency direction, contract parity, forbidden imports, artifact identity, and secret scanning as appropriate. Use structured checks where available; a filename search alone cannot prove correct ownership.

Use review for requirements, architecture tradeoffs, usability, and whether evidence answers the real question. CI success does not automatically imply product acceptance.

The utility shipped in this kit checks this documentation package only. It does not implement G0–G7 in your application. Record your real commands, CI jobs, reviewers, and release policy in your adopted `AGENTS.md` and verification records.
