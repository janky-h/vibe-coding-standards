# Development workflow

English | [简体中文](../zh-CN/docs/development-workflow.md)

Use the same sequence for humans and agents: understand the request, define the behavior, identify the owner, make a bounded change, verify evidence, and integrate. Scale the amount of documentation to the change while preserving the applicable decisions.

## 1 Establish context and classify the work

Read root and affected module instructions. Inspect the working tree, current branch, dependencies, existing requirements, and relevant code. Record the baseline revision and any existing failures. Do not overwrite other work or install dependencies from an assumed root workspace.

| Change | Required preparation |
| --- | --- |
| New feature or intentional change to behavior, permissions, data meaning, or compatibility | Product brief before technical design, test implementation, or product code |
| Defect restoring already specified behavior | Defect record, architectural cause analysis, and a new regression test file |
| Refactor with no intended behavior change | Scope, invariants to preserve, dependency impact, and verification plan |
| Dependency, build, or development-tool change | Compatibility, reproducibility, and affected build or runtime checks |
| Documentation-only change | Source accuracy, link checks, consistency, and privacy review |

A bug fix may change today's faulty output without introducing new product policy. If the expected behavior is undecided, resolve it as a product decision before coding. Read-only investigation may precede a product brief. An isolated experiment may reduce uncertainty, but it must not become production implementation before the applicable readiness gate.

## 2 Specify the product outcome

For features, complete a [product brief](../templates/PRODUCT-BRIEF.md). Include users, permissions, scope, normal and abnormal flows, data meaning, interface states, and observable acceptance criteria. Use one brief for a feature spanning several components.

For each changed screen, dialog, wizard step, or important card, embed a low-fidelity sketch. Label it with its UI identifier and connect controls to field and element descriptions. Include materially different states. A linked prototype alone is insufficient. Text wireframes are acceptable when they convey actual layout and controls clearly.

Resolve questions that materially affect implementation with the accountable decision-maker. Record smaller reversible assumptions. If scope changes during implementation, update the brief before implementing the new behavior.

Choose one authoritative requirements location. Versioned Markdown is sufficient. If a team also uses a collaborative document service, fetch before editing, preserve rich resources, write through a supported interface, and read back the result. Verify semantic content and links; an exit code alone is not proof of a successful remote update. Keep the versioned mirror consistent.

## 3 Design the smallest complete change

Trace the affected flow and choose the correct domain or application owner. Write the [technical design](../templates/TECHNICAL-DESIGN.md), including invariants, contracts, state transitions, dependencies, security, migration, and failure recovery where applicable.

For feature extensions, follow the [stable-core architecture rules](extensible-architecture.md). Identify the existing extension point and classify expected edits as feature, declaration, composition, generated output, UI, or core mechanism. Explain why each proposed core edit is necessary. Prefer an existing neutral contract; do not introduce a runtime plugin framework without a demonstrated need.

Compare at least one credible alternative when the choice affects long-term ownership or compatibility. Avoid speculative abstractions and unrelated rewrites. Define tests that would disprove the design, including boundary failures.

For a defect, use the [defect record](../templates/DEFECT.md). When two entry points should behave identically, compare them using the same inputs and state. Locate the first divergent contract. Do not copy the working path into a separate implementation.

## 4 Divide work and establish ownership

Use a [task record](../templates/TASK.md) for each independently deliverable unit. State files or modules owned, prohibited scope, input contracts, dependencies, acceptance criteria, and required evidence.

Parallelize independent work after agreeing on shared contracts. Use separate branches and worktrees when concurrent edits could interfere. Reserve shared environments separately. Follow the [collaboration protocol](collaboration.md); do not ask multiple agents to independently solve the same shared state transition and merge their guesses later.

## 5 Implement in reviewable increments

Build a vertical slice through the real owner and adapters. Add the defect regression before the fix where practical. Keep changes scoped, preserve existing compatibility, and update affected contracts and documentation together.

Run focused checks as feedback arrives. Never change assertions solely to accept an unexplained failure. If the diagnosis changes, update the evidence and design before extending the patch.

Use ordinary authorized development actions without repeated permission requests. Escalate material product ambiguity, unauthorized access, destructive action, or a proposed gate exception with the concrete reason and alternatives.

## 6 Verify the integrated behavior

Run relevant static checks, focused regressions, affected integration tests, and builds from their documented directories. Add wider tests when the dependency impact justifies them. Record exact commands and outcomes.

For runtime-bound behavior, build and load the changed artifact, confirm the running revision, and exercise the affected real interface. Check results and persistence, not just success messages. A build that was never loaded cannot verify a runtime fix.

After each trial, capture the [verification record](../templates/VERIFICATION.md): run identity, reached stages, first divergence, terminal outcome, output evidence, and follow-up findings. Do not rerun an uncertain effectful action until its outcome is reconciled. Respect stop requests and release only resources owned by the task.

For web projects adopting the [DSphere testing profile](web-testing.md), each meaningful code change and repair automatically triggers browser acceptance with dsphere-agent and DSphere Browser. Diagnose and fix confirmed in-scope defects, add regressions, rebuild, verify the loaded application, and retest within the configured finite budget. Missing setup follows the [MCP installation guide](dsphere-agent-installation.md); do not mark unavailable testing as passed.

## 7 Review and integrate

A reviewer checks the final combined diff against requirements, architectural invariants, and the declared change footprint. Confirm that a feature did not add duplicate catalogs or business-specific branches to generic infrastructure. The integrator resolves conflicts with the affected owners, reruns impacted checks, and records the integrated revision.

Use the [pull request template](../templates/PULL-REQUEST.md). Commits need a concise subject and a body explaining the change, reason, and verification. For defect fixes, include the new regression file and command result.

Do not erase history or overwrite another contributor's changes to simplify integration. Branch strategy and push permissions are explicit project policy. For repositories with independent nested repositories, publish the referenced component commit before advancing the parent pointer when publication is authorized.

## 8 Release and close

Apply the release gate before publication or deployment. Validate the exact release artifact, migration sequence, monitoring, stop conditions, and recovery procedure. Build success, integration, and release are distinct milestones.

Close with what changed, the responsible owner, restored invariants, tested paths, commands and outcomes, and remaining limits. For product work, include requirements and verification links. For defects, identify the regression and any unexecuted failing-baseline check. Clean up owned temporary resources after preserving the necessary evidence.
