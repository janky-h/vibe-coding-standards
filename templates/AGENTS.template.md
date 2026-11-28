# Repository instructions

English | [简体中文](../zh-CN/templates/AGENTS.template.md)

Copy this file into your project's root `AGENTS.md`. Replace every bracketed field and delete these adoption instructions. Do not run example commands as if they were verified project commands.

## Purpose and authority

- Product purpose: [one sentence].
- Accountable maintainer: [role or team reference].
- Instruction precedence: [root versus module rules and how explicit overrides work].
- Authorized actions: [local editing, tests, commits, pushes, external writes, releases].
- Actions needing a separate decision: [specific consequential actions].
- Applicable standards: [location of adopted standard and gates].

## Project map

| Directory | Responsibility | Instruction file | Command working directory |
| --- | --- | --- | --- |
| [path] | [owner and boundary] | [path] | [path] |

State whether this is a single package, workspace, monorepo, or integration of independent repositories. Do not assume root-level package commands.

## Verified commands

| Purpose | Working directory | Exact command | Prerequisites |
| --- | --- | --- | --- |
| Install | [path] | [command] | [runtime and lockfile] |
| Static checks | [path] | [command] | [requirements] |
| Focused tests | [path] | [command] | [requirements] |
| Integration tests | [path] | [command] | [fixtures and services] |
| Build | [path] | [command] | [configuration] |
| Runtime verification | [path] | [command or procedure] | [artifact identity check] |

## Architecture rules

1. Trace the affected operation and identify the business owner before coding.
2. Keep UI, API, tools, and persistence details in adapters; share application behavior across equivalent entry points.
3. Pass operation identity, permissions, revisions, and cancellation explicitly. Do not rely on mutable global state.
4. Keep one authoritative execution and verification path. Do not add bypasses to make one case pass.
5. Define bounded retries, idempotency, unknown outcomes, recovery, and cleanup at the responsible owner.
6. Keep secrets and unauthorized user content out of code, logs, fixtures, and external tools.
7. Add ordinary capabilities in their owning feature modules through one authoritative declaration and the existing registration/dispatch contract. Do not add business-specific branches to generic gateways, bridges, planners, or storage mechanisms.
8. Permit explicit startup registration and generated projections; do not duplicate catalogs or introduce arbitrary runtime loading. Declarations never grant their own authority.
9. Classify the expected change footprint before coding. Justify core edits with a shared invariant or contract need, compatibility strategy, and affected-consumer tests. Check the final diff and extension conformance before integration.

## Workflow and gates

- Features: complete the product brief and acceptance criteria before technical design or implementation. Resolve material product questions first.
- Defects: record evidence → cause → invariant → owner; add a new independent regression file; verify the real failed boundary.
- Other changes: document scope, preserved invariants, and proportionate checks.
- Run required gates against the final integrated revision. Record exact commands and outcomes; never invent success.
- Keep requirements at [path] and associated designs, tasks, and verification at [path convention].
- Test layout: [language-standard location and naming].
- Runtime build identity: [how to verify the actual loaded artifact].
- Gate exceptions: [authorized decision-maker and record location].

## Automatic web testing and repair

For a web application, adopt this section and fill in its configuration. For a project without web behavior, mark it not applicable with a reason.

- Test stack: dsphere-agent MCP and DSphere Browser, using the current installed skill. Follow the adopted installation guide before first use; do not silently substitute another browser.
- Approved application URL and environment: [values].
- Test identity, fixtures, allowed side effects, and cleanup: [values].
- Application build/start/reload procedure and loaded-revision check: [values].
- Browser resource reservation and evidence directory: [values].
- Repair budget: [finite limit; starter policy is three repair iterations per task], with per-run timeout [limit].
- After each meaningful change, repair, or relevant integration, automatically run affected browser acceptance cases after focused tests and build.
- Automatically diagnose and fix confirmed in-scope defects at the shared owner, add a new regression file and necessary integration coverage, rebuild, and retest original and impacted cases. Routine authorized iterations need no new permission request.
- Review every run and record both application and browser-tool versions, expected/actual outcomes, sanitized evidence, defects, changes, regressions, and remaining limits.
- Stop for unresolved effects, missing authority, product ambiguity, unavailable prerequisites, cancellation, or exhausted budget. Record the blocker; never claim skipped tests passed. Production writes and publication are separate permissions.

## Collaboration

- Inspect existing work and ownership claims before editing. Preserve unrelated changes.
- Concurrent editing uses [worktree and session registry policy].
- Shared-contract owner: [role]. Integration owner: [role].
- Shared runtime and database reservation: [mechanism].
- Branch and merge strategy: [policy]. Push and release authority: [policy].
- Handoffs include changes, contracts, verification, unresolved risks, and resource ownership.

## Completion

Report the outcome, root cause when applicable, owner, invariants, changed paths, test files, commands and results, runtime evidence, documentation links, and remaining limits. Distinguish implemented, verified, merged, and released.
