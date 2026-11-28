# Collaboration between people and coding agents

English | [简体中文](../zh-CN/docs/collaboration.md)

Multiple agents are useful when work can be separated by responsibility. They also create integration risk: each can produce locally plausible code based on a different assumption. Shared contracts and explicit ownership prevent that drift.

## Roles

| Role | Responsibility |
| --- | --- |
| Product decision-maker | Chooses intended behavior, scope, priorities, and permissions |
| Technical owner | Owns architecture and shared contracts |
| Implementer | Delivers a bounded change with tests and evidence |
| Reviewer | Challenges the final result against requirements and invariants |
| Integrator | Owns merge order, conflict resolution, and combined verification |
| Release owner | Authorizes and checks publication or deployment |

People can combine roles. Agents can investigate, implement, review, and integrate within delegated authority. Assign an accountable person for consequential product and release decisions. An agent review is useful evidence, not automatic permission to merge or deploy.

## Before parallel work

1. Record the task objective and current baseline.
2. Agree on shared types, error semantics, ownership, and acceptance criteria.
3. Assign each task a scope and explicit dependencies using the [task template](../templates/TASK.md).
4. Assign one integrator and a shared-contract owner.
5. Choose isolated worktrees or another mechanism that prevents writers from overwriting each other.
6. Reserve shared databases, runtimes, test accounts, ports, and build outputs independently of Git isolation.

Parallelize independent adapters, tests against an agreed contract, or read-only investigations. Sequence changes when one task's design is another's input. Do not delegate merely to increase the number of agents.

## Session registry

For concurrent editing, keep an untracked coordination record in a location visible to all worktrees, such as the repository's common Git directory. A task board or coordination service can serve the same purpose across machines.

Record a synthetic session ID, task, branch, workspace reference, claimed paths, shared resources, activity, last heartbeat, and integration owner. Avoid credentials and user content. Update the record at meaningful boundaries and release claims when finished.

A registry is an advisory claim, not a lock. Use actual coordination or locking for exclusive operations. A stale heartbeat is a reason to check ownership, not permission to kill a process or delete work. Configure a heartbeat and lease policy appropriate to the team.

## Worktree and resource isolation

Each concurrent writer SHOULD use a dedicated branch and worktree. Worktrees do not isolate databases, browser sessions, deployment targets, generated files outside the worktree, or shared caches with mutable state.

Give shared runtime mutation one owner. Record who built, installed, or reloaded an artifact and the exact revision other testers will exercise. A tester MUST recheck the build identity after another session changes the environment. Do not restart a shared service or replace a shared build while another task depends on it without coordination.

## Communication and handoffs

Send concise updates when evidence changes the plan, a contract changes, a dependency becomes ready, or a task is blocked. Separate verified facts from proposals. Report ownership conflicts before editing contested files.

A handoff MUST include:

- Objective, scope, baseline, and current branch or patch reference.
- Files changed and the application owner affected.
- Contract decisions, assumptions, and dependencies.
- Exact verification commands, outcomes, and artifact identity.
- Unresolved questions, known failures, and next action.
- Resource ownership and cleanup obligations.

A handoff must be usable without reading the entire chat history. Durable decisions belong in project records, not only in agent memory.

## Integration protocol

The integrator updates the target baseline according to repository policy, reviews contributions, resolves overlapping contracts with their owners, and reruns the affected gates on the combined revision. Do not claim integration success based solely on separate branch tests.

Never resolve a conflict by blindly choosing “ours” or “theirs.” Explain which intended behavior survives and test it. Preserve other contributors' uncommitted work. Force pushes, destructive resets, publishing, and production operations require the authority stated in project policy; a desire to finish quickly does not supply that authority.

## Stop and resume

On cancellation, stop issuing new effects, reconcile operations already dispatched, and preserve a bounded handoff. Do not repeat an uncertain action merely to determine whether the first one happened.

On resume, verify the baseline, contracts, runtime revision, permissions, and resource ownership again. Old screenshots, cached handles, and remembered branch state may no longer be valid.

## Disagreement

Resolve technical disagreement using requirements, invariants, and evidence. Use a small experiment when safe. Escalate choices that change product policy or exceed the delegated scope. Record the chosen tradeoff and decision-maker; do not let competing implementations silently decide the product.
