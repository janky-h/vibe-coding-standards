# Worked example of a shared task status defect

English | [简体中文](../zh-CN/examples/task-status-consistency.md)

This is a synthetic teaching example. The checks below describe evidence a real change would need; they are not claims that an application was built or tested in this repository.

## Reported behavior

A task page shows “Completed,” but refreshing it shows “Failed” and no saved result. An API client reports failure for the same task.

The existing requirement says a task is complete only after its result is durably stored. This is a defect restoring an established requirement, so a new product brief is unnecessary. A new policy allowing completion without saved output would instead require a product decision.

## Investigate the whole flow

```text
UI → start-task adapter → task application → worker
                                  │             │
                                  │             └─ calculation returned
                                  └─ result store → status verifier → response
```

The reproduction pauses the result store, allows calculation to finish, and then makes the save fail. Capture the same operation's events and read the durable state. If the UI declares completion on the worker callback before saving, while the API waits for storage, that evidence establishes the cause.

| Evidence | Cause | Broken invariant | Correct owner |
| --- | --- | --- | --- |
| UI terminal status precedes failed result save for the same operation | UI and API use different definitions of completion | Success requires a stored result | Task application lifecycle owner |

Before observing these events, this explanation remains a hypothesis. Do not patch it based solely on the screenshot.

## Design the correction

The application owner manages `accepted → running → saving → succeeded`. A save failure results in an explicit failure with a stable reason. Both UI and API consume this same state contract. A worker computation result is an intermediate fact, not terminal success.

The storage port returns a verified save receipt. Only then can the lifecycle owner publish success. If storage and terminal status are separate durable writes, define atomicity or recovery: use one transaction where available, or a persisted receipt and reconciliation that prevents a crash between writes from losing the result relationship.

Recovery checks the existing operation and receipt before retrying. Use a stable operation identity to prevent duplicate results. Optional telemetry failure does not rewrite a stored success. Do not add a timeout that merely keeps the success label visible longer.

## Divide the work

| Task | Owner | Dependency | Boundary |
| --- | --- | --- | --- |
| Define lifecycle and persistence contract | Technical owner | Existing requirement | Shared state semantics |
| Implement lifecycle and storage correction | Agent A | Agreed contract | Task application and storage adapter |
| Update UI and API mapping | Agent B | Agreed contract | Presentation and transport only |
| Review and integrate | Integrator | Both contributions | Combined diff and verification |

The two implementers use separate worktrees. They do not both edit the state contract. Shared test storage is isolated or reserved.

## Required verification

Create a new file such as `tasks/test/completion-after-save.regression.test.ts`, following the adopting project's language conventions.

- Before the fix, make the save fail after computation and observe premature UI success.
- After the fix, assert that neither entry point reports success before the save receipt.
- Feed the same controlled save failure through UI and API adapters into the real application owner; assert equivalent business outcomes.
- At the storage integration boundary, exercise successful persistence, save failure, and interruption between result and status updates where applicable.
- Check restart recovery, duplicate requests, cancellation during save, and an out-of-order callback from an older operation.
- Build and load the changed application. Record the loaded revision, repeat the scenario, refresh, and inspect the stored result.

Do not claim all these cases passed because a mocked state helper passed. Attach actual command results and runtime evidence in a real implementation.

## Completion statement to fill with evidence

“Moved completion authority into the task application owner. UI and API now share the persisted-state contract. The new regression reproduces failed persistence and prevents premature success. [Commands and outcomes.] [Runtime revision and observed result.] [Remaining limitations.]”
