# Quick start

English | [简体中文](../zh-CN/docs/quick-start.md)

First time adopting the standard? Use the [project setup guide and copyable prompts](project-setup.md) to prepare a new or existing repository. This page walks through the first development task after setup.

Start with one small, useful behavior and one person accountable for the result. Ask the agent to explain unfamiliar terms as they appear. More agents help only after the work has clear boundaries.

## The first hour

1. **Describe the outcome.** Write who needs the change, what they do, what they should see, and what is out of scope. Add one success case and one failure case.
2. **Find the owner.** Ask the agent to trace the existing request from entry point to business rule, side effect, storage, and result. For a new project, choose the smallest structure that separates these responsibilities.
3. **Agree on the contract.** Specify inputs, outputs, permission checks, errors, and when an operation is actually complete.
4. **Plan one reviewable change.** Identify files, tests, dependencies, and anything requiring a product decision. Resolve material unknowns before implementation.
5. **Implement and verify.** Run the relevant tests and build. For a runtime change, exercise the real boundary using the newly built artifact.
6. **Read the evidence.** Ask what passed, what failed, what was not tested, and whether the result was saved. Review the diff before integrating.

For a small feature, the product brief can fit on one page. Cover applicable behavior rather than generating pages of filler. An absent requirement is not the same as a requirement explicitly marked not applicable.

## A possible project layout

```text
AGENTS.md
README.md
docs/
  architecture.md
  prd/
    task-history.md
iterations/
  task-history/
    design.md
    tasks.md
    verification.md
  internal/
    status-consistency/
      defect.md
      verification.md
src/
  tasks/
    domain/
    application/
    adapters/
    test/
```

This is an example, not a mandatory scaffold. A tiny module may use a few files instead of separate folders. Follow language conventions for tests and package layout. A repository with independent projects must document each command's working directory; do not assume a root workspace exists.

## A first-task prompt

> Read the applicable repository instructions and inspect the current working tree. Help me deliver [outcome]. First classify the change and trace the affected behavior. For a feature, prepare a concise product brief with observable acceptance criteria before technical design or implementation. For a defect, show failure evidence, the root cause, the broken invariant, and the responsible module before fixing it. Identify unresolved decisions that would change the implementation. Then complete the authorized work in small steps, preserve unrelated work, run the applicable gates, and report evidence and remaining limitations. Do not invent commands or test results.

Replace `[outcome]` with a concrete request such as: “A user can see whether their background task finished, including after a page refresh.”

## Before adding a second agent

Give each task a bounded responsibility, an agreed interface, and acceptance criteria. Choose one integrator. Separate branches and worktrees protect files, but shared databases, ports, build outputs, and runtime sessions also need ownership. Read the [collaboration protocol](collaboration.md).

## Words you will encounter

| Term | Plain meaning |
| --- | --- |
| Owner | The module responsible for a behavior; separately, the person accountable for decisions about it |
| Invariant | A condition that must remain true, such as “a task is successful only after its result is stored” |
| Contract | The agreed inputs, outputs, errors, and guarantees of a boundary |
| Adapter | Code that translates an interface or technology into the application's contract |
| Port | An interface through which application logic asks for an external capability |
| Fixture | Controlled test data or a reproducible test environment |
| Regression | A previously fixed failure that comes back |
| Idempotency | Repeating the same request has the same intended effect as executing it once |
| Gate | A checkpoint with evidence required before work advances |
